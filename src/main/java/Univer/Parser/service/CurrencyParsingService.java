package Univer.Parser.service;

import Univer.Parser.dto.FetchResult;
import io.micrometer.core.instrument.Timer;
import io.micrometer.observation.Observation;
import io.micrometer.observation.ObservationRegistry;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.stereotype.Service;

import java.time.LocalDate;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.Executor;
import java.util.function.Supplier;

@Slf4j
@Service
public class CurrencyParsingService {

    private final CbrRateSource rateSource;
    private final CurrencyXmlParser parser;
    private final RatePersistenceService persistenceService;
    private final ParserMetrics metrics;
    private final ObservationRegistry observationRegistry;
    private final Executor parserExecutor;

    /**
     * Single-flight по дате: ConcurrentHashMap.computeIfAbsent/putIfAbsent
     * заменяет synchronized-метод. Операции чтения/вставки в CHM не блокируют
     * весь объект, а гарантия "одна загрузка на дату" остаётся.
     */
    private final ConcurrentHashMap<LocalDate, CompletableFuture<FetchResult>> inFlight =
            new ConcurrentHashMap<>();

    public CurrencyParsingService(CbrRateSource rateSource,
                                  CurrencyXmlParser parser,
                                  RatePersistenceService persistenceService,
                                  ParserMetrics metrics,
                                  ObservationRegistry observationRegistry,
                                  @Qualifier("parserExecutor") Executor parserExecutor) {
        this.rateSource = rateSource;
        this.parser = parser;
        this.persistenceService = persistenceService;
        this.metrics = metrics;
        this.observationRegistry = observationRegistry;
        this.parserExecutor = parserExecutor;
    }

    /**
     * Синхронный запуск. Если такой же парсинг уже идёт, вызывающий поток
     * получает результат той же операции, а не запускает вторую загрузку.
     */
    public FetchResult fetchAndSaveRates() {
        LocalDate date = LocalDate.now();
        CompletableFuture<FetchResult> own = new CompletableFuture<>();
        CompletableFuture<FetchResult> running = inFlight.putIfAbsent(date, own);

        if (running != null) {
            metrics.taskCoalesced();
            log.info("Парсинг за {} уже выполняется, ожидаю общий результат", date);
            return running.join();
        }

        try {
            FetchResult result = doFetch(date);
            own.complete(result);
            return result;
        } catch (RuntimeException | Error exception) {
            own.completeExceptionally(exception);
            throw exception;
        } finally {
            inFlight.remove(date, own);
        }
    }

    private FetchResult doFetch(LocalDate date) {
        long startedNanos = System.nanoTime();
        Timer.Sample fetchSample = metrics.startTimer();
        boolean success = false;

        Observation fetchObservation = Observation.createNotStarted(
                        "parser.fetch", observationRegistry)
                .start();

        try (Observation.Scope ignored = fetchObservation.openScope()) {
            String xml = timedStage("parser.download", "download", rateSource::fetchXml);

            CurrencyXmlParser.ParseResult parsed = timedStage(
                    "parser.parse", "parse", () -> parser.parse(xml, date));
            if (parsed.rates().isEmpty()) {
                throw new IllegalStateException("В XML не найдено ни одной валюты");
            }

            int saved = timedStage(
                    "parser.persist", "persist",
                    () -> persistenceService.replaceRates(parsed.rates(), date));

            metrics.recordsRejected(parsed.rejected());
            metrics.recordsSaved(saved);

            long durationMs = (System.nanoTime() - startedNanos) / 1_000_000;
            success = true;
            log.info("Парсинг завершён: сохранено={}, отклонено={}, длительность={} мс",
                    saved, parsed.rejected(), durationMs);
            return new FetchResult(saved, durationMs);
        } catch (RuntimeException exception) {
            fetchObservation.error(exception);
            log.error("Парсинг завершился ошибкой: {}", exception.getMessage(), exception);
            throw exception;
        } finally {
            if (success) {
                metrics.taskSucceeded();
            } else {
                metrics.taskFailed();
            }
            metrics.stopFetch(fetchSample, success);
            fetchObservation.stop();
        }
    }

    /**
     * Каждый этап получает отдельный Observation (он же span в OpenTelemetry)
     * и таймер с гистограммой. Ошибка этапа помечает и дочерний span, и родителя.
     */
    private <T> T timedStage(String observationName, String stage, Supplier<T> action) {
        Timer.Sample sample = metrics.startTimer();
        Observation observation = Observation.createNotStarted(observationName, observationRegistry)
                .lowCardinalityKeyValue("parser.stage", stage)
                .start();

        try (Observation.Scope ignored = observation.openScope()) {
            return action.get();
        } catch (RuntimeException exception) {
            observation.error(exception);
            throw exception;
        } finally {
            metrics.stopStage(sample, stage);
            observation.stop();
        }
    }

    public CompletableFuture<FetchResult> fetchRatesAsync() {
        return CompletableFuture.supplyAsync(this::fetchAndSaveRates, parserExecutor);
    }
}
