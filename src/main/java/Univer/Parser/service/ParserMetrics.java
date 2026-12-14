package Univer.Parser.service;

import io.micrometer.core.instrument.Counter;
import io.micrometer.core.instrument.MeterRegistry;
import io.micrometer.core.instrument.Timer;
import org.springframework.stereotype.Component;

import java.time.Duration;
import java.util.Map;

/**
 * Прикладные метрики парсера. Это не замена HTTP/JVM-метрикам Actuator,
 * а бизнес-разрез: сколько запусков, сколько записей сохранено,
 * где именно проходит время (download / parse / persist).
 */
@Component
public class ParserMetrics {

    private final MeterRegistry registry;
    private final Counter successfulTasks;
    private final Counter failedTasks;
    private final Counter coalescedTasks;
    private final Counter savedRecords;
    private final Counter rejectedRecords;
    private final Timer fetchSuccessTimer;
    private final Timer fetchErrorTimer;
    private final Map<String, Timer> stageTimers;

    public ParserMetrics(MeterRegistry registry) {
        this.registry = registry;

        this.successfulTasks = Counter.builder("currency.parser.tasks")
                .description("Количество завершённых парсингов")
                .tag("result", "success")
                .register(registry);
        this.failedTasks = Counter.builder("currency.parser.tasks")
                .description("Количество завершённых парсингов")
                .tag("result", "error")
                .register(registry);
        this.coalescedTasks = Counter.builder("currency.parser.tasks")
                .description("Количество завершённых парсингов")
                .tag("result", "coalesced")
                .register(registry);

        this.savedRecords = Counter.builder("currency.parser.records")
                .description("Записи, фактически записанные в БД")
                .tag("result", "saved")
                .register(registry);
        this.rejectedRecords = Counter.builder("currency.parser.records")
                .description("Записи, отклонённые при разборе")
                .tag("result", "rejected")
                .register(registry);

        this.fetchSuccessTimer = fetchTimer("success");
        this.fetchErrorTimer = fetchTimer("error");
        this.stageTimers = Map.of(
                "download", stageTimer("download"),
                "parse", stageTimer("parse"),
                "persist", stageTimer("persist")
        );
    }

    private Timer fetchTimer(String outcome) {
        return Timer.builder("currency.parser.fetch")
                .description("Полное время одного цикла парсинга")
                .tag("outcome", outcome)
                .publishPercentileHistogram()
                .serviceLevelObjectives(
                        Duration.ofMillis(50), Duration.ofMillis(100), Duration.ofMillis(250),
                        Duration.ofMillis(500), Duration.ofSeconds(1), Duration.ofSeconds(2),
                        Duration.ofSeconds(5), Duration.ofSeconds(10), Duration.ofSeconds(30))
                .register(registry);
    }

    private Timer stageTimer(String stage) {
        return Timer.builder("currency.parser.stage")
                .description("Время этапа парсинга")
                .tag("stage", stage)
                .publishPercentileHistogram()
                .serviceLevelObjectives(
                        Duration.ofMillis(1), Duration.ofMillis(5), Duration.ofMillis(10),
                        Duration.ofMillis(50), Duration.ofMillis(100), Duration.ofMillis(250),
                        Duration.ofMillis(500), Duration.ofSeconds(1), Duration.ofSeconds(5),
                        Duration.ofSeconds(15))
                .register(registry);
    }

    public Timer.Sample startTimer() {
        return Timer.start(registry);
    }

    public void stopFetch(Timer.Sample sample, boolean success) {
        sample.stop(success ? fetchSuccessTimer : fetchErrorTimer);
    }

    public void stopStage(Timer.Sample sample, String stage) {
        Timer timer = stageTimers.get(stage);
        if (timer != null) {
            sample.stop(timer);
        }
    }

    public void taskSucceeded() {
        successfulTasks.increment();
    }

    public void taskFailed() {
        failedTasks.increment();
    }

    public void taskCoalesced() {
        coalescedTasks.increment();
    }

    public void recordsSaved(int count) {
        savedRecords.increment(count);
    }

    public void recordsRejected(int count) {
        rejectedRecords.increment(count);
    }
}
