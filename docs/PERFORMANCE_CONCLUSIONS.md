# Выводы об улучшении производительности

**Автор:** Прибылов Василий (dartmew)  
**Проект:** currency-rate-parser, вариант 4  
**Стенд:** JDK 21.0.13.1, H2 2.4.240, 100 000 синтетических строк (100 валют ×
1000 дат, seed 4), JMeter 5.6.3, 16 логических CPU. Baseline и optimized
использовали одинаковые БД, heap `-Xms512m -Xmx2g`, пул H2 и сценарии.
Optimized-прогон включал Actuator/Micrometer/OpenTelemetry, то есть сравнение
консервативное. Ошибок HTTP в финальных прогонах — 0.

## Итоговая таблица

| Сценарий | Метрика | Baseline | Optimized | Эффект |
|---|---|---:|---:|---:|
| JMeter mixed | throughput | 858,4 req/s | 937,0 req/s | +9,2 % |
| JMeter mixed | average | 10,41 мс | 3,07 мс | −70,5 % |
| JMeter mixed | p95 | 26,00 мс | 6,00 мс | −76,9 % |
| `/api/rate/{code}/{date}` | p95 | 30,95 мс | 5,00 мс | −83,8 % |
| Analytics (100k строк) | throughput | 20,9 req/s | 118,2 req/s | ×5,66 (+465,6 %) |
| Analytics | average | 412,51 мс | 13,77 мс | −96,7 % |
| Analytics | p95 | 599,45 мс | 180,90 мс | −69,8 % |
| JMH, 50 валют | for → parallel | 94,96 мкс | 105,83 мкс | parallel медленнее на 11,4 % |
| JMH, 1000 валют | for → parallel | 1766,36 мкс | 1171,35 мкс | ×1,51 быстрее |
| JMH, 1000 валют | аллокации parallel | 3,32 МБ/оп | 3,59 МБ/оп | +8,1 % |

## Что именно дало ускорение

- **Аналитика:** вместо `findAll()` и пяти `parallelStream()` агрегаты
  `count/sum/avg/count(distinct)`, `group by` и top-3 считаются в СУБД. В Java
  возвращаются только несколько чисел и три строки; память приложения — O(1)
  вместо O(N), heap и GC получают меньше нагрузки.
- **Индексы:** `UNIQUE(currency_code, date)` ускорил точечный поиск,
  `idx_currency_rates_date` — выборки и сортировку по дате,
  `idx_currency_rates_rate` перевёл `ORDER BY rate DESC LIMIT 3` в `index sorted`.
  По `EXPLAIN` H2 точечный запрос использует уникальный индекс, а top-3 — индекс
  по `rate`. См. [H2 EXPLAIN](evidence/h2-explain.txt).
- **Итерация по измерению:** без индекса по `rate` optimized-версия показывала
  analytics p95 795,60 мс и 79,8 req/s. После добавления индекса — p95 180,90 мс
  и 118,2 req/s; средняя задержка `findTopRates` в Grafana упала примерно с 45 до
  6 мс.
- **Параллелизм:** `synchronized` на всей загрузке заменён на single-flight
  через `ConcurrentHashMap<LocalDate, CompletableFuture<FetchResult>>`. Один
  поток выполняет загрузку, остальные ждут общий результат; глобального монитора
  нет.
- **Транзакции и запись:** короткая `@Transactional` только вокруг
  `deleteByDate + saveAll + flush`; `deleteAll(existing)` (N+1 по DELETE) заменён
  одним bulk-DELETE.
- **Ресурсы:** ограниченный пул `5/5/100`, graceful shutdown, Logback
  `AsyncAppender` с bounded queue вместо открытия файла на каждую строку, таймауты
  WebClient, удалён неограниченный кэш контроллера.
- **JVM/GC:** под нагрузкой JFR показал 5 GC-пауз суммарно 34,4 мс за 18 с
  (максимум 20,2 мс); в GC-логе 16 young-пауз и ни одной Full GC; heap после GC —
  в районе 26–74 МБ. Парсинг 54 валют создаёт около 0,24 МБ на операцию (JMH).

## Где смотреть доказательства

- [Итоговый отчёт](Итоговый_отчет_вариант_4.pdf),
  [DOCX](Итоговый_отчет_вариант_4.docx): разделы 4.2 (результаты), 6 (JMH),
  7 (память/GC), 10 (выводы и ограничения).
- [Презентация](../presentation/Итоговая_презентация_вариант_4.pdf):
  слайды 9–10 (JMeter и индекс `rate`), 11 (JMH), 12 (GC), 15 (выводы).
- [Сводная таблица JMeter](../loadtest/results/jmeter-summary.csv),
  [HTML-отчёты JMeter](../loadtest/results/).
- [JMH-результаты](evidence/jmh-result.json), [JFR](evidence/optimized.jfr),
  [GC-лог](evidence/optimized-gc.log),
  [VisualVM Monitor](evidence/visualvm-monitor.png),
  [Grafana-дашборд](evidence/grafana-dashboard-final.png).
