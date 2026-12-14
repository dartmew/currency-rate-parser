# Настройка JVM, VisualVM, Micrometer и Prometheus

**Автор:** Прибылов Василий (dartmew)  
**Проект:** currency-rate-parser, вариант 4

Подробные версии с таблицами, графиками и скриншотами:
[Итоговый отчёт](Итоговый_отчет_вариант_4.pdf):
раздел 3 (Actuator/Micrometer/Prometheus), раздел 4 (Grafana/JMeter),
раздел 7.1 (JVM/VisualVM), приложения А.3–А.4. Дополнительно —
[README проекта](../README.md), разделы 5 и 9.

---

## 1. JVM

- JDK: **OpenJDK 21.0.13.1+2-LTS (Eclipse Temurin)**, `target release 17`.
- G1 GC, heap при нагрузочных тестах: `-Xms512m -Xmx2g`.
- JMX для VisualVM:

```powershell
java -Xms512m -Xmx2g `
  -Dcom.sun.management.jmxremote `
  -Dcom.sun.management.jmxremote.port=9010 `
  -Dcom.sun.management.jmxremote.rmi.port=9010 `
  -Dcom.sun.management.jmxremote.authenticate=false `
  -Dcom.sun.management.jmxremote.ssl=false `
  -Djava.rmi.server.hostname=127.0.0.1 `
  -jar target\Parser-0.0.1-SNAPSHOT.jar --spring.profiles.active=perf
```

- JFR:

```powershell
jcmd <pid> JFR.start name=perf `
  "filename=C:/work/optimized.jfr" settings=profile duration=120s
jcmd <pid> JFR.stop name=perf
```

- GC-лог:

```powershell
java -Xms512m -Xmx2g `
  "-Xlog:gc*:file=.work/gc/optimized-gc.log:time,uptime,level,tags" `
  -jar target\Parser-0.0.1-SNAPSHOT.jar --spring.profiles.active=perf
```

- Heap/thread dump:

```powershell
jcmd <pid> GC.heap_info
jcmd <pid> GC.class_histogram
jcmd <pid> GC.heap_dump .work/optimized-heap.hprof
curl.exe http://localhost:8080/actuator/threaddump -o threaddump.json
```

## 2. VisualVM

Использовалась **VisualVM 2.2.2** с OpenJDK 21. Подключение по JMX к порту 9010:

```powershell
visualvm.exe --jdkhome "C:\Program Files\Eclipse Adoptium\jdk-21.0.13.10002-hotspot" `
  --openjmx 127.0.0.1:9010
```

Во вкладке **Monitor** отображаются CPU usage, GC activity, Heap, Classes и Threads.
Скриншот под HTTP-нагрузкой (`/api/answer` + `/api/analytics`):

[visualvm-monitor.png](evidence/visualvm-monitor.png)

Подробнее о JMX-запуске приложения — в [README проекта](../README.md), раздел 9.
JFR-запись и отчёты `jcmd` дают воспроизводимые доказательства тех же метрик:

- [optimized.jfr](evidence/optimized.jfr)
- [jfr-gc-pauses.txt](evidence/jfr-gc-pauses.txt)
- [jfr-allocation-by-class.txt](evidence/jfr-allocation-by-class.txt)
- [jcmd-class-histogram.txt](evidence/jcmd-class-histogram.txt)
- [optimized-gc.log](evidence/optimized-gc.log)

## 3. Micrometer

Зависимости: `spring-boot-starter-actuator`, `micrometer-registry-prometheus`,
`spring-boot-starter-opentelemetry`.

Actuator endpoints (локально открыты для учебного проекта):

```text
/actuator/health
/actuator/info
/actuator/metrics/http.server.requests
/actuator/threaddump
/actuator/heapdump
/actuator/httpexchanges
/actuator/prometheus
```

Кастомные метрики в `ParserMetrics`:

| Метрика | Тип | Назначение |
|---|---|---|
| `currency.parser.tasks{result=success\|error\|coalesced}` | Counter | Число завершённых парсингов и присоединившихся вызовов |
| `currency.parser.records{result=saved\|rejected}` | Counter | Сохранённые и отклонённые записи |
| `currency.parser.fetch{outcome}` | Timer + histogram | Полное время цикла парсинга |
| `currency.parser.stage{stage=download\|parse\|persist}` | Timer + histogram | Время этапов |

Автоматические метрики: `http.server.requests`, `jvm.gc.pause_seconds`,
`jvm_memory_used_bytes`, `hikaricp_connections_*`, `executor_*`,
`spring_data_repository_invocations_seconds_*`.

Пример проверки:

```powershell
curl.exe http://localhost:8080/actuator/metrics/currency.parser.tasks
curl.exe http://localhost:8080/actuator/metrics/currency.parser.stage
curl.exe http://localhost:8080/actuator/metrics/http.server.requests
```

## 4. Prometheus и Grafana

- Prometheus scrape каждые 2 с: `metrics_path: /actuator/prometheus`,
  локальный target `127.0.0.1:8080` (в compose — `app:8080`).
- Конфигурации:
  [prometheus.yml](../infra/prometheus/prometheus.yml),
  [prometheus-local.yml](../infra/prometheus/prometheus-local.yml).
- Grafana datasource и dashboard:
  [provisioning](../infra/grafana/provisioning/),
  [currency-parser.json](../infra/grafana/dashboards/currency-parser.json).
- Docker-стек: [docker-compose.yml](../infra/docker-compose.yml).

Проверка:

```powershell
curl.exe "http://localhost:9090/api/v1/targets"
curl.exe "http://localhost:3000/api/health"
```

Скриншоты и снимок метрик:

- [Grafana: финальный прогон](evidence/grafana-dashboard-final.png)
- [Prometheus metrics snapshot](evidence/prometheus-metrics.txt)
- [Grafana: полный дашборд](evidence/grafana-dashboard.png)

## 5. Что получилось по итогам профилирования

- JFR: 5 GC-пауз, суммарно 34,4 мс, средняя 6,89 мс, максимальная 20,2 мс за 18 с.
- GC-лог: 16 young-пауз, 0 Full GC; в окне нагрузки и fetch — 4 паузы около 30 мс.
- Heap после GC: 26–74 МБ; `jcmd heap_info`: used ≈ 340 МБ, total 512 МБ,
  max 2 ГБ.
- Основные классы в heap: `byte[]` 18,0 МБ, `String` 3,5 МБ, `Class` 3,2 МБ;
  большая часть — инфраструктура/буферы, а не сущности `CurrencyRate`.
- Реальный fetch: 1 048,59 мс, из них download 915,14 мс, parse 54,47 мс,
  persist 70,70 мс (Jaeger). Сеть — основной вклад, не парсинг.

Сводка результатов и выводы — в [PERFORMANCE_CONCLUSIONS.md](PERFORMANCE_CONCLUSIONS.md).
