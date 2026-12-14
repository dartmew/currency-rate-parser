# Currency Rate Parser — итоговая работа по управлению производительностью (вариант 4)

Многопоточный Spring Boot-сервис для загрузки, разбора и хранения курсов валют ЦБ РФ.
Проект доработан под критерии дисциплины «Управление производительностью приложений»:
Actuator/Micrometer/Prometheus, Grafana, JMeter, JMH, JFR/GC, VisualVM и OpenTelemetry/Jaeger.

**Стек:** Java 21 (target 17), Spring Boot 4.1.2, Spring Data JPA, H2, WebClient,
Actuator, Micrometer, Prometheus, OpenTelemetry (Micrometer Tracing bridge), Jaeger,
Logback, JUnit 5, JMH 1.37, JMeter 5.6.3.

---

## 1. Что исправлено по сравнению с исходной версией

| Проблема в исходном проекте | Решение |
|---|---|
| `synchronized fetchAndSaveRates()` сериализовал все вызовы, включая ожидание сети | Single-flight через `ConcurrentHashMap<LocalDate, CompletableFuture<FetchResult>>`: одна фактическая загрузка на дату, ожидающие получают её результат; нет глобальной блокировки |
| `repository.findAll()` + пять `parallelStream()` в `/api/analytics` грузили все строки в heap | Агрегаты (`count`, `sum`, `avg`, `count(distinct)`), группировка и top-3 считаются SQL-запросами; в Java приходят проекции и три строки |
| `findByDate` + `deleteAll(existing)` — SELECT и N отдельных DELETE | Массовый `delete from CurrencyRate where date = :date` одной командой; запись в БД вынесена в короткую `@Transactional`-транзакцию |
| Не было индексов, кроме первичного ключа | Уникальный ключ `(currency_code, date)`, индексы по `date` и `rate` |
| `Executors.newFixedThreadPool(5)` с неограниченной очередью | `ThreadPoolTaskExecutor` с bounded queue (100), graceful shutdown (30 с), `AbortPolicy`, проброс контекста наблюдений в async-потоки |
| `LoggingService` открывал `FileOutputStream` на каждую строку, очередь была неограниченной, поток — daemon | Logback `RollingFileAppender` + `AsyncAppender` с очередью 1024, `neverBlock=true`, ротацией и нормальной остановкой; логи пишутся через SLF4J |
| `System.out`/`System.err` в контроллере и сервисе | SLF4J (`@Slf4j`), MDC с `traceId/spanId` в шаблоне |
| Неограниченный `ConcurrentHashMap`-кэш в контроллере | Удалён: после перезагрузки курсов он мог отдавать устаревшие данные, а размер не ограничивался. Точечный запрос идёт по уникальному индексу |
| Нет таймаута у WebClient | Таймаут ответа 10 с и `block` не более 15 с |
| `Thread` на каждый запрос `/api/fetch/thread` | Удалён; асинхронный запуск идёт через ограниченный `parserExecutor` |

Дополнительно добавлены прогрев/валидация параметров пагинации (1..200), понятные 400 на
некорректную дату и поле сортировки, защита от двух одновременных загрузок одной даты
уникальным ограничением БД.

---

## 2. Соответствие критериям итоговой работы

| Критерий | Где реализовано |
|---|---|
| 1. Actuator, health/info/metrics, thread dump, HTTP-запросы | `spring-boot-starter-actuator`, `management.endpoints.web.exposure.include`, `HttpExchangeConfig`, `AsyncConfig`; `/actuator/threaddump`, `/actuator/metrics/http.server.requests`, `/actuator/httpexchanges`, `/actuator/heapdump` |
| 2. Prometheus + Grafana, JMeter, throughput/latency, `@Transactional`, индексы | `micrometer-registry-prometheus`, `ParserMetrics`, `RatePersistenceService`, `@Table(indexes = ...)`, `CurrencyRateRepository`; конфигурация Grafana лежит в `infra` |
| 3. Кастомные метрики Micrometer, JMH, сравнение многопоточных решений, GC | `ParserMetrics` (counter + timer с гистограммой/SLO), `CurrencyParsingBenchmark`, `-prof gc`; JFR/GC-логи и `optimized.jfr` — в `docs/evidence` |
| 4. OpenTelemetry/Jaeger, логирование этапов, сложность алгоритмов, bounded contexts | `Observation` на `parser.fetch/download/parse/persist`, OTLP-экспорт в Jaeger, корреляция логов; анализ сложности — в отчёте, архитектурные границы — в разделе ниже |
| Транзакции в блокирующей модели | `RatePersistenceService.replaceRates()` — `@Transactional` только вокруг записи; сетевой вызов и парсинг вне транзакции |
| Индексы и отсутствие N+1 | уникальный `(currency_code, date)`, `idx_currency_rates_date`, `idx_currency_rates_rate`; N+1-удаление заменено одним bulk-DELETE, аналитика — агрегатами БД |

---

## 3. Архитектура

```text
Univer.Parser/
├── config/
│   ├── AsyncConfig.java            # bounded parserExecutor + graceful shutdown
│   ├── HttpExchangeConfig.java     # in-memory HTTP exchanges, capacity 100
│   └── SchedulingConfig.java       # @Scheduled, отключается профилем perf
├── controller/CurrencyController.java
├── dto/                            # FetchResult, AnalyticsResponse
├── entity/CurrencyRate.java        # JPA-сущность, индексы/уникальность
├── repository/                     # JPA + агрегирующие проекции
├── service/
│   ├── CbrRateSource.java          # WebClient + таймауты
│   ├── CurrencyXmlParser.java      # чистый парсер, стратегии FOR/STREAM/PARALLEL
│   ├── CurrencyParsingService.java # single-flight, Observation, метрики
│   ├── RatePersistenceService.java # @Transactional-запись
│   ├── CurrencyAnalyticsService.java
│   └── ParserMetrics.java          # кастомные counter/timer
└── ParserApplication.java
```

Модульный монолит разделён по границам ответственности:
**ingestion** (источник, парсер, single-flight, планировщик) → **rates** (сущность,
репозиторий, агрегаты, транзакционная запись) → **API/observability** (контроллер,
Actuator, метрики, трейсинг). API-контракт и БД-модель не смешиваются с внешним HTTP.
Если вынести ingestion в отдельный сервис, контракт уже готов: XML → список `CurrencyRate`;
для обмена подошёл бы событийный/outbox-паттерн, а `RatePersistenceService` стал бы
идемпотентным потребителем. В текущем учебном объёме разделение сделано на уровне
пакетов и зависимостей, без преждевременного разбиения на микросервисы.

**БД (H2):**

```sql
currency_rates(id, currency_code, currency_name, rate, daily_change, date)
PRIMARY KEY (id)
UNIQUE (currency_code, date)
INDEX idx_currency_rates_date (date)
INDEX idx_currency_rates_rate (rate)
```

---

## 4. Запуск и проверка

Требования: JDK 17+ (проверено на JDK 21), Maven не требуется — используется wrapper.

```powershell
# Windows PowerShell
.\mvnw.cmd clean test
.\mvnw.cmd spring-boot:run
```

```bash
# Linux / macOS
./mvnw clean test
./mvnw spring-boot:run
```

Ожидаемо: **17 тестов**, `BUILD SUCCESS`. Приложение — `http://localhost:8080`,
Swagger — `http://localhost:8080/swagger-ui/index.html`.

### Основные endpoint

| Метод | Путь | Назначение |
|---|---|---|
| GET | `/api/answer?page=0&size=20&sortBy=date&direction=desc` | Пагинация, сортировка только по разрешённым полям |
| GET | `/api/rate/USD/2025-01-01` | Один курс по коду и дате |
| POST | `/api/fetch` | Синхронный парсинг с single-flight |
| POST | `/api/fetch/async` | Запуск в ограниченном пуле, 202 Accepted |
| GET | `/api/analytics` | Агрегаты и top-3 на стороне БД |

### Actuator

```text
/actuator/health
/actuator/info
/actuator/metrics/http.server.requests
/actuator/metrics/currency.parser.tasks
/actuator/metrics/currency.parser.stage
/actuator/metrics/currency.parser.records
/actuator/threaddump
/actuator/heapdump
/actuator/httpexchanges
/actuator/prometheus
```

`heapdump` и `loggers` в учебном проекте намеренно открыты; в production их закрывают
аутентификацией и отдельным management-портом.

### Профиль нагрузочного теста

```powershell
java -jar target\Parser-0.0.1-SNAPSHOT.jar `
  --spring.profiles.active=perf `
  --spring.datasource.url="jdbc:h2:file:C:/path/to/rates"
```

В профиле `perf` отключён планировщик, чтобы внешний HTTP-источник не создавал фоновую
нагрузку. Для наполнения 100k строк и JMeter-тестов см. `loadtest` и `scripts`.

---

## 5. Метрики

### Автоматические

- `http_server_requests_seconds_*` — throughput, ошибки, p95/p99 по HTTP endpoint;
- `jvm_gc_pause_seconds_*`, `jvm_gc_overhead`, `jvm_memory_used_bytes`,
  `jvm_gc_memory_allocated_bytes_total` — память/GC;
- `hikaricp_connections_*` — пул соединений;
- `executor_*` — пул `parserExecutor`;
- `spring_data_repository_invocations_seconds_*` — вызовы репозиториев (Boot 4).

### Кастомные (бизнес-разрез)

- `currency_parser_tasks_total{result="success|error|coalesced"}` — число завершённых
  парсингов; `coalesced` — вызов, присоединившийся к уже идущей загрузке;
- `currency_parser_records_total{result="saved|rejected"}` — сколько записей попало в БД
  и сколько отклонено разбором;
- `currency_parser_fetch_seconds_*{outcome="success|error"}` — полное время цикла;
- `currency_parser_stage_seconds_*{stage="download|parse|persist"}` — время этапов.

Проверка:

```powershell
curl.exe http://localhost:8080/actuator/metrics/currency.parser.tasks
curl.exe http://localhost:8080/actuator/prometheus
```

### Prometheus + Grafana

Готовый стек находится в `infra`:

```bash
cd infra
docker compose up -d --build
```

- Prometheus: `http://localhost:9090` (scrape `/actuator/prometheus` каждые 2 с);
- Grafana: `http://localhost:3000` (`admin/admin`, dashboards уже provisioned);
- Jaeger UI: `http://localhost:16686`.

Dashboard `infra/grafana/dashboards/currency-parser.json` содержит 12 панелей:
HTTP throughput/p95, ошибки, heap, GC pauses/overhead, parser tasks/stage p95,
saved/rejected, Hikari, executor, latency методов репозитория. Для локального запуска
без Docker используйте `prometheus-local.yml` и provisioning из `.work` либо импортируйте
dashboard вручную.

---

## 6. Трейсинг и логи

- Micrometer `Observation` создаёт span'ы `parser.fetch`, `parser.download`,
  `parser.parse`, `parser.persist`; HTTP-серверный span создаётся автоматически.
- Трассировка уходит по OTLP/HTTP на `http://localhost:4318/v1/traces`; `management.tracing.sampling.probability=1.0`.
- В Jaeger видна цепочка: `http post /api/fetch` → `parser.fetch` →
  `parser.download` → `http get` + `parser.parse` + `parser.persist`.
- Лог-шаблон содержит `[traceId,spanId]`, поэтому запись парсинга можно найти по
  идентификатору трейса.
- Дублирующий OTLP-экспорт метрик отключён: `management.otlp.metrics.export.enabled=false`,
  метрики идут в Prometheus.

Запуск Jaeger локально: `jaeger-all-in-one.exe` (порты 4318/16686), либо сервис
`jaeger` из compose.

---

## 7. JMH-бенчмарк

```powershell
.\scripts\run-jmh.ps1 -WarmupIterations 3 -MeasurementIterations 10
```

Скрипт компилирует `src/test/java`, генерирует JMH-классы, собирает минимальный
classpath и запускает `CurrencyParsingBenchmark` с `-prof gc`.

Итог (JDK 21, 16 логических CPU, 1 поток JMH, `-f 1`):

| Валют | for loop | Stream | parallelStream |
|---|---:|---:|---:|
| 50 (реальный профиль ЦБ) | 94.96 ± 1.39 мкс | 96.38 ± 3.97 мкс | 105.83 ± 0.61 мкс |
| 1000 (нагрузочный профиль) | 1766.36 ± 17.56 мкс | 1810.38 ± 39.75 мкс | 1171.35 ± 13.68 мкс |

Аллокации: при 50 валютах — 0.23/0.23/0.24 МБ на операцию, при 1000 —
3.32/3.32/3.59 МБ. Для реального ответа ЦБ (~50 валют) выбран `FOR_LOOP`:
parallelStream добавляет ~11% времени и ~6% аллокаций. На 1000 валютах он выигрывает
у последовательного варианта ~1.5×, но платит +8% аллокаций и конкуренцией за общий
ForkJoinPool. Поэтому стратегия выбора должна зависеть от размера батча.

---

## 8. Нагрузочное тестирование

Данные: H2, 100 000 строк (100 валют × 1000 дат), синтетический набор
`scripts/generate_perf_data.py` (seed 4). Baseline — исходная версия, optimized — текущая
c индексами и агрегатами БД; планировщик в обоих вариантах отключён.

JMeter 5.6.3, mixed: 60 потоков (30 на `/api/answer` + 30 на `/api/rate`), 1800 запросов;
analytics: 10 потоков, 100 запросов. Ошибок — 0.

| Сценарий | Метрика | Baseline | Optimized | Изменение |
|---|---|---:|---:|---:|
| Mixed | throughput, req/s | 858.4 | 937.0 | +9.2% |
| Mixed | avg, мс | 10.41 | 3.07 | −70.5% |
| Mixed | p95, мс | 26.00 | 6.00 | −76.9% |
| `/api/rate` | p95, мс | 30.95 | 5.00 | −83.8% |
| Analytics | throughput, req/s | 20.9 | 118.2 | +465.6% |
| Analytics | avg, мс | 412.51 | 13.77 | −96.7% |
| Analytics | p95, мс | 599.45 | 180.90 | −69.8% |

JMeter JTL и HTML-отчёты: `loadtest/results`. Grafana-скриншоты:
`docs/evidence/grafana-dashboard-final.png`. Сводка JMeter:
`loadtest/results/jmeter-summary.csv`.

---

## 9. Профилирование памяти и VisualVM

JVM запускается с G1 GC (`-Xms512m -Xmx2g`). JFR-профиль за 18 с под нагрузкой:
5 пауз, суммарно 34.4 мс, средняя 6.89 мс, максимальная 20.2 мс. В GC-логе под нагрузкой
видны 4 young-паузы (около 30 мс суммарно) и ни одной Full GC; heap после сборки
держится в районе 26–74 МБ. JFR allocation sampling: `java.time.Instant` 34.2%,
`byte[]` 21.6%, H2 `ValueRow` 6.0%, `Long` 5.9%. Heap histogram после нагрузки:
`byte[]` ~18 МБ, `String` ~3.5 МБ, `Class` ~3.2 МБ; доминируют буферы/метаданные
фреймворка и H2, утечки нет.

JFR-файл и отчёты: `docs/evidence/optimized.jfr`, `jfr-*.txt`,
`jcmd-class-histogram.txt`, `optimized-gc.log`.

**VisualVM:** для подключения нужен JMX-порт. Пример запуска:

```powershell
java -Xms512m -Xmx2g `
  -Dcom.sun.management.jmxremote `
  -Dcom.sun.management.jmxremote.port=9010 `
  -Dcom.sun.management.jmxremote.rmi.port=9010 `
  -Dcom.sun.management.jmxremote.authenticate=false `
  -Dcom.sun.management.jmxremote.ssl=false `
  -jar target\Parser-0.0.1-SNAPSHOT.jar
```

В VisualVM: `File → Add JMX Connection → localhost:9010`. Далее вкладки Monitor
(CPU/heap/threads), Sampler и Heap Dump. Фактический скриншот вкладки Monitor под
HTTP-нагрузкой: `docs/evidence/visualvm-monitor.png`. Для анализа без GUI используйте
JFR/`jcmd` (команды в отчёте) — они дают те же данные в автоматизируемом виде.

---

## 10. Тесты

- `ParserApplicationTests` — 6 slice-тестов контроллера (включая 400 на неверную дату и
  размер страницы);
- `CurrencyXmlParserTest` — 8 тестов (все три стратегии, отклонённые записи);
- `CurrencyParsingServiceTest` — 2 теста (single-flight и освобождение in-flight после
  ошибки);
- Итого **17** тестов, все зелёные.

```powershell
.\mvnw.cmd test
```

---

## 11. Где лежат материалы

Полная карта материалов по пяти требованиям проверки —
[`docs/README.md`](docs/README.md).

В репозитории:

- `docs/README.md` — навигация по исходникам, презентации, Grafana/JMeter, выводам
  и отчёту о настройке;
- `docs/PERFORMANCE_CONCLUSIONS.md` — краткие выводы до/после;
- `docs/SETUP_JVM_VISUALVM_MICROMETER_PROMETHEUS.md` — настройка JVM, VisualVM,
  Micrometer и Prometheus;
- `docs/Итоговый_отчет_вариант_4.docx` / `.pdf` — полный отчёт;
- `presentation/Итоговая_презентация_вариант_4.pptx` / `.pdf` — презентация;
- `docs/evidence` — скриншоты Grafana/VisualVM/Jaeger, thread/heap-дампы, JFR, GC-лог,
  логи, JMH-результаты;
- `docs/charts` — графики JMH/JMeter/GC;
- `loadtest` — JMX-планы, 2000 уникальных пар, JTL и HTML-отчёты;
- `infra` — Prometheus, Grafana provisioning/dashboard, docker-compose, Jaeger;
- `scripts` — генерация данных, анализ JMeter, расчёт графиков.
