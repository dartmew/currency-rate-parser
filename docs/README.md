# Материалы итоговой работы — вариант 4

**Автор:** Прибылов Василий (GitHub: [dartmew](https://github.com/dartmew))  
**Проект:** [currency-rate-parser](https://github.com/dartmew/currency-rate-parser)  
**Дисциплина:** «Управление производительностью приложений»

Этот файл — карта материалов для проверки. Основной подробный документ —
[«Итоговый отчёт»](Итоговый_отчет_вариант_4.pdf)
([DOCX](Итоговый_отчет_вариант_4.docx)), презентация —
[PPTX](../presentation/Итоговая_презентация_вариант_4.pptx)
([PDF](../presentation/Итоговая_презентация_вариант_4.pdf)).

## Соответствие требованиям

| Что нужно сдать | Где лежит |
|---|---|
| Исходный код в репозитории на GitHub | [`src/main`](../src/main/java/Univer/Parser/), [`src/test`](../src/test/java/Univer/Parser/), [`pom.xml`](../pom.xml), [`README.md`](../README.md) |
| Презентация с анализом производительности | [`presentation/`](../presentation/) |
| Графики из Grafana | [`docs/evidence/grafana-dashboard-final.png`](evidence/grafana-dashboard-final.png), [`Grafana dashboard JSON`](../infra/grafana/dashboards/currency-parser.json) |
| Таблица отчёта JMeter | [`loadtest/results/jmeter-summary.csv`](../loadtest/results/jmeter-summary.csv), HTML-отчёты в [`loadtest/results/`](../loadtest/results/) |
| Выводы об улучшении производительности | [Краткие выводы](PERFORMANCE_CONCLUSIONS.md), разделы 4.2 и 10 [отчёта](Итоговый_отчет_вариант_4.pdf), слайды 9, 10 и 15 [презентации](../presentation/Итоговая_презентация_вариант_4.pdf) |
| Отчёт о JVM, VisualVM, Micrometer и Prometheus | [Настройка JVM/VisualVM/Micrometer/Prometheus](SETUP_JVM_VISUALVM_MICROMETER_PROMETHEUS.md), разделы 3, 4 и 7.1 [отчёта](Итоговый_отчет_вариант_4.pdf) |

---

## 1. Исходный код

- [Основной код приложения](../src/main/java/Univer/Parser/) —
  `controller`, `service`, `repository`, `entity`, `config`, `dto`.
- [JUnit-тесты](../src/test/java/Univer/Parser/) — 17 тестов
  (`ParserApplicationTests`, `CurrencyXmlParserTest`, `CurrencyParsingServiceTest`).
- [JMH-бенчмарк](../src/test/java/Univer/Parser/benchmark/CurrencyParsingBenchmark.java) —
  сравнение `for`, `Stream`, `parallelStream`.
- [pom.xml](../pom.xml) — зависимости Actuator, Micrometer, Prometheus, OpenTelemetry, JMH.
- [README проекта](../README.md) — архитектура, запуск, метрики, JMX/JFR, JMeter/JMH.
- [Dockerfile](../Dockerfile), [docker-compose](../infra/docker-compose.yml) — запуск приложения и стека наблюдаемости.

## 2. Презентация

- [Итоговая презентация PPTX](../presentation/Итоговая_презентация_вариант_4.pptx)
- [Итоговая презентация PDF](../presentation/Итоговая_презентация_вариант_4.pdf)

Содержит: исходные проблемы, архитектуру, Actuator/Micrometer, Grafana/JMeter,
индекс `rate`, JMH, JVM/GC, OpenTelemetry/Jaeger, сложность, выводы и ограничения.

## 3. Графики Grafana и отчёт JMeter

**Grafana:**

- [Финальный скриншот дашборда](evidence/grafana-dashboard-final.png)
- [Полный скриншот дашборда](evidence/grafana-dashboard.png)
- [Скриншот для презентации](evidence/grafana-dashboard-slide.png)
- [JSON-дашборд](../infra/grafana/dashboards/currency-parser.json)
- [Provisioning Grafana](../infra/grafana/provisioning/)
- [Конфигурация Prometheus](../infra/prometheus/)

**JMeter:**

- [Сводная таблица CSV](../loadtest/results/jmeter-summary.csv)
- [Сводная таблица JSON](../loadtest/results/jmeter-summary.json)
- HTML-отчёты:
  - [baseline-mixed](../loadtest/results/baseline-mixed/html-report/index.html)
  - [optimized-mixed](../loadtest/results/optimized-mixed/html-report/index.html)
  - [baseline-analytics](../loadtest/results/baseline-analytics/html-report/index.html)
  - [optimized-analytics](../loadtest/results/optimized-analytics/html-report/index.html)
- [JTL-результаты и HTML-отчёты](../loadtest/results/)
- [JMX-план mixed](../loadtest/mixed.jmx), [JMX-план analytics](../loadtest/analytics.jmx)
- [CSV с уникальными парами code/date](../loadtest/rate-lookup.csv)

## 4. Выводы об улучшении производительности

- [Краткие выводы с таблицей результатов](PERFORMANCE_CONCLUSIONS.md)
- [Итоговый отчёт](../docs/Итоговый_отчет_вариант_4.pdf), разделы 4.2 и 10
- [Презентация](../presentation/Итоговая_презентация_вариант_4.pdf), слайды 9, 10, 15
- [JMeter-таблица](../loadtest/results/jmeter-summary.csv)
- [JMH-результаты](evidence/jmh-result.json)

## 5. Отчёт о настройке JVM, VisualVM, Micrometer и Prometheus

- [Настройка JVM, VisualVM, Micrometer и Prometheus](SETUP_JVM_VISUALVM_MICROMETER_PROMETHEUS.md)
- [Итоговый отчёт](Итоговый_отчет_вариант_4.pdf): раздел 3 (Actuator, Micrometer, Prometheus),
  раздел 4 (Grafana и JMeter), раздел 7.1 (JVM и VisualVM), приложения А.3–А.4.
- [VisualVM Monitor](evidence/visualvm-monitor.png)
- [JFR-профиль](evidence/optimized.jfr), [GC-лог](evidence/optimized-gc.log),
  [JFR GC-паузы](evidence/jfr-gc-pauses.txt),
  [JFR-аллокации](evidence/jfr-allocation-by-class.txt)
- [Гистограмма heap](evidence/jcmd-class-histogram.txt),
  [heap info](evidence/jcmd-heap-info.txt), [thread dump](evidence/actuator-threaddump.json)
- [Снимок метрик Prometheus](evidence/prometheus-metrics.txt)
- [Конфигурация Prometheus](../infra/prometheus/prometheus.yml)
