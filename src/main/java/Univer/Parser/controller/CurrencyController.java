package Univer.Parser.controller;

import Univer.Parser.dto.AnalyticsResponse;
import Univer.Parser.dto.FetchResult;
import Univer.Parser.entity.CurrencyRate;
import Univer.Parser.repository.CurrencyRateRepository;
import Univer.Parser.service.CurrencyAnalyticsService;
import Univer.Parser.service.CurrencyParsingService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.Parameter;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Sort;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.server.ResponseStatusException;

import java.time.LocalDate;
import java.time.format.DateTimeParseException;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.concurrent.CompletableFuture;

@Slf4j
@RestController
@RequestMapping("/api")
@Tag(name = "Курсы валют", description = "Парсер курсов ЦБ РФ")
public class CurrencyController {

    private static final Set<String> ALLOWED_SORT_FIELDS =
            Set.of("rate", "date", "currencyCode", "currencyName");
    private static final int MAX_PAGE_SIZE = 200;

    private final CurrencyRateRepository repository;
    private final CurrencyParsingService parsingService;
    private final CurrencyAnalyticsService analyticsService;

    public CurrencyController(CurrencyRateRepository repository,
                              CurrencyParsingService parsingService,
                              CurrencyAnalyticsService analyticsService) {
        this.repository = repository;
        this.parsingService = parsingService;
        this.analyticsService = analyticsService;
    }

    @Operation(summary = "Получить курсы", description = "Возвращает постраничный список курсов с сортировкой")
    @GetMapping("/answer")
    public Page<CurrencyRate> getAnswer(
            @Parameter(description = "Номер страницы (с 0)", example = "0")
            @RequestParam(defaultValue = "0") int page,
            @Parameter(description = "Размер страницы (1..200)", example = "10")
            @RequestParam(defaultValue = "10") int size,
            @Parameter(description = "Поле сортировки: rate, date, currencyCode, currencyName", example = "rate")
            @RequestParam(defaultValue = "date") String sortBy,
            @Parameter(description = "Направление сортировки: asc / desc", example = "desc")
            @RequestParam(defaultValue = "desc") String direction) {

        if (page < 0) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "page должен быть >= 0");
        }
        if (size < 1 || size > MAX_PAGE_SIZE) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST,
                    "size должен быть в диапазоне 1.." + MAX_PAGE_SIZE);
        }
        if (!ALLOWED_SORT_FIELDS.contains(sortBy)) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST,
                    "Недопустимое поле сортировки: " + sortBy);
        }

        Sort.Direction sortDirection;
        try {
            sortDirection = Sort.Direction.fromString(direction);
        } catch (IllegalArgumentException exception) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST,
                    "direction должен быть asc или desc");
        }

        return repository.findAll(PageRequest.of(page, size, Sort.by(sortDirection, sortBy)));
    }

    @Operation(
            summary = "Курс валюты на конкретную дату",
            description = "Возвращает курс указанной валюты (например, USD, EUR) на заданную дату. " +
                    "Дата в формате yyyy-MM-dd. Если данных за эту дату нет — вернётся пустой массив."
    )
    @GetMapping("/rate/{code}/{date}")
    public List<CurrencyRate> getRateByCodeAndDate(
            @Parameter(description = "Код валюты по ISO 4217", example = "USD")
            @PathVariable String code,
            @Parameter(description = "Дата в формате yyyy-MM-dd", example = "2026-11-02")
            @PathVariable String date) {

        LocalDate localDate;
        try {
            localDate = LocalDate.parse(date);
        } catch (DateTimeParseException exception) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST,
                    "date должна быть в формате yyyy-MM-dd");
        }

        // Раньше здесь был неограниченный ConcurrentHashMap-кэш: он рос без
        // вытеснения и отдавал устаревшие значения после перезагрузки курсов.
        // Теперь запрос идёт в БД по составному уникальному индексу.
        return repository.findByCurrencyCodeAndDate(
                code.trim().toUpperCase(Locale.ROOT), localDate);
    }

    @Operation(summary = "Ручной запуск парсинга", description = "Синхронно скачивает курсы и сохраняет в БД")
    @PostMapping("/fetch")
    public ResponseEntity<Map<String, Object>> fetchNow() {
        FetchResult result = parsingService.fetchAndSaveRates();
        return ResponseEntity.ok(Map.of(
                "status", "completed",
                "savedRecords", result.savedRecords(),
                "durationMs", result.durationMs()
        ));
    }

    @Operation(
            summary = "Ручной запуск парсинга (асинхронно)",
            description = "Запускает парсинг в ограниченном пуле потоков. " +
                    "Возвращает 202 Accepted сразу; повторный запрос во время выполнения " +
                    "не создаёт вторую загрузку."
    )
    @PostMapping("/fetch/async")
    public ResponseEntity<Map<String, Object>> fetchAsync() {
        CompletableFuture<FetchResult> future = parsingService.fetchRatesAsync();

        future.whenComplete((result, exception) -> {
            if (exception != null) {
                log.error("Асинхронный парсинг завершился ошибкой", exception);
            } else {
                log.info("Асинхронный парсинг завершён: сохранено {}", result.savedRecords());
            }
        });

        return ResponseEntity.status(HttpStatus.ACCEPTED).body(Map.of(
                "status", "accepted",
                "message", "Parsing started in bounded executor. Check /api/answer in a few seconds."
        ));
    }

    @Operation(
            summary = "Аналитика по курсам",
            description = "Агрегаты считает СУБД; в приложение возвращаются только сводные числа и top-3."
    )
    @GetMapping("/analytics")
    public Object getAnalytics() {
        AnalyticsResponse analytics = analyticsService.getAnalytics();
        if (analytics.totalRecords() == 0) {
            return Map.of("message", "Нет данных. Сначала вызовите POST /api/fetch");
        }
        return analytics;
    }
}
