# -*- coding: utf-8 -*-
"""Сборка итогового отчёта в DOCX."""
from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
EVIDENCE = DOCS / "evidence"
CHARTS = DOCS / "charts"
OUTPUT = DOCS / "Итоговый_отчет_вариант_4.docx"

DARK = RGBColor(0x1F, 0x38, 0x64)
MID = RGBColor(0x2F, 0x55, 0x97)
GRAY = RGBColor(0x4B, 0x55, 0x63)


class Report:
    def __init__(self):
        self.doc = Document()
        self.doc.core_properties.author = "Прибылов Василий (dartmew)"
        self.doc.core_properties.title = "Анализ и оптимизация производительности многопоточного парсера курсов валют"
        self.doc.core_properties.subject = "Управление производительностью приложений — вариант 4"
        self.doc.core_properties.comments = "https://github.com/dartmew/currency-rate-parser"
        self._setup_page()
        self._setup_styles()
        self._setup_header_footer()

    def _setup_page(self):
        section = self.doc.sections[0]
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.left_margin = Cm(2.0)
        section.right_margin = Cm(2.0)
        section.top_margin = Cm(1.8)
        section.bottom_margin = Cm(1.7)
        section.different_first_page_header_footer = True

    def _setup_styles(self):
        styles = self.doc.styles
        normal = styles["Normal"]
        normal.font.name = "Calibri"
        normal.font.size = Pt(10.5)
        normal.paragraph_format.space_after = Pt(5)
        normal.paragraph_format.line_spacing = 1.12
        normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")

        for name, size, color, before, after in [
            ("Heading 1", 16, DARK, 18, 8),
            ("Heading 2", 13, MID, 14, 5),
            ("Heading 3", 11.5, DARK, 10, 4),
        ]:
            style = styles[name]
            style.font.name = "Calibri"
            style.font.size = Pt(size)
            style.font.bold = True
            style.font.color.rgb = color
            style.paragraph_format.space_before = Pt(before)
            style.paragraph_format.space_after = Pt(after)
            style.paragraph_format.keep_with_next = True

    def _setup_header_footer(self):
        section = self.doc.sections[0]
        header = section.header.paragraphs[0]
        header.text = "Управление производительностью приложений · итоговая работа · вариант 4"
        header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for run in header.runs:
            run.font.size = Pt(8)
            run.font.color.rgb = GRAY

        footer = section.footer.paragraphs[0]
        footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = footer.add_run("— ")
        run.font.size = Pt(8)
        fld_begin = OxmlElement("w:fldChar")
        fld_begin.set(qn("w:fldCharType"), "begin")
        instr = OxmlElement("w:instrText")
        instr.set(qn("xml:space"), "preserve")
        instr.text = " PAGE "
        fld_end = OxmlElement("w:fldChar")
        fld_end.set(qn("w:fldCharType"), "end")
        run._r.append(fld_begin)
        run._r.append(instr)
        run._r.append(fld_end)
        run2 = footer.add_run(" —")
        run2.font.size = Pt(8)

    def h1(self, text):
        return self.doc.add_heading(text, level=1)

    def h2(self, text):
        return self.doc.add_heading(text, level=2)

    def h3(self, text):
        return self.doc.add_heading(text, level=3)

    def p(self, text):
        return self.doc.add_paragraph(text)

    def lead(self, lead, text):
        paragraph = self.doc.add_paragraph()
        run = paragraph.add_run(lead)
        run.bold = True
        paragraph.add_run(text)
        return paragraph

    def bullets(self, items):
        for item in items:
            self.doc.add_paragraph(item, style="List Bullet")

    def numbered(self, items):
        for index, item in enumerate(items, 1):
            paragraph = self.doc.add_paragraph(f"{index}. {item}")
            paragraph.paragraph_format.left_indent = Cm(0.75)
            paragraph.paragraph_format.first_line_indent = Cm(-0.75)

    def page_break(self):
        self.doc.add_page_break()

    def figure(self, filename, caption, width_cm=16.6):
        paragraph = self.doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.keep_with_next = True
        paragraph.add_run().add_picture(str(filename), width=Cm(width_cm))
        cap = self.doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.paragraph_format.space_after = Pt(9)
        run = cap.add_run(caption)
        run.italic = True
        run.font.size = Pt(9)
        run.font.color.rgb = GRAY

    def table(self, caption, headers, rows, widths=None, font_size=8.5):
        cap = self.doc.add_paragraph()
        cap.paragraph_format.keep_with_next = True
        cap.paragraph_format.space_before = Pt(6)
        cap.paragraph_format.space_after = Pt(3)
        run = cap.add_run(caption)
        run.italic = True
        run.font.size = Pt(9)
        run.font.color.rgb = GRAY

        table = self.doc.add_table(rows=1, cols=len(headers))
        table.style = "Table Grid"
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False

        header_row = table.rows[0]
        tr_pr = header_row._tr.get_or_add_trPr()
        tbl_header = OxmlElement("w:tblHeader")
        tbl_header.set(qn("w:val"), "true")
        tr_pr.append(tbl_header)

        header_cells = header_row.cells
        for index, text in enumerate(headers):
            cell = header_cells[index]
            cell.text = ""
            paragraph = cell.paragraphs[0]
            run = paragraph.add_run(text)
            run.bold = True
            run.font.size = Pt(font_size)
            run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            shading = OxmlElement("w:shd")
            shading.set(qn("w:fill"), "1F3864")
            cell._tc.get_or_add_tcPr().append(shading)
            if widths:
                cell.width = Cm(widths[index])

        for row_values in rows:
            new_row = table.add_row()
            row_tr_pr = new_row._tr.get_or_add_trPr()
            cant_split = OxmlElement("w:cantSplit")
            row_tr_pr.append(cant_split)
            cells = new_row.cells
            for index, value in enumerate(row_values):
                cell = cells[index]
                cell.text = ""
                paragraph = cell.paragraphs[0]
                run = paragraph.add_run(str(value))
                run.font.size = Pt(font_size)
                if widths:
                    cell.width = Cm(widths[index])

        after = self.doc.add_paragraph()
        after.paragraph_format.space_after = Pt(3)
        return table

    def code(self, text, size=8.0):
        paragraph = self.doc.add_paragraph()
        paragraph.paragraph_format.left_indent = Cm(0.35)
        paragraph.paragraph_format.right_indent = Cm(0.2)
        paragraph.paragraph_format.space_before = Pt(3)
        paragraph.paragraph_format.space_after = Pt(7)
        paragraph.paragraph_format.keep_together = True
        p_pr = paragraph._p.get_or_add_pPr()
        shading = OxmlElement("w:shd")
        shading.set(qn("w:val"), "clear")
        shading.set(qn("w:color"), "auto")
        shading.set(qn("w:fill"), "F1F5F9")
        p_pr.append(shading)
        run = paragraph.add_run(text)
        run.font.name = "Consolas"
        run.font.size = Pt(size)
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")

    def title_page(self):
        for _ in range(2):
            self.doc.add_paragraph()
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run("УПРАВЛЕНИЕ ПРОИЗВОДИТЕЛЬНОСТЬЮ ПРИЛОЖЕНИЙ")
        run.bold = True
        run.font.size = Pt(15)
        run.font.color.rgb = MID

        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(26)
        run = p.add_run("ИТОГОВАЯ РАБОТА")
        run.bold = True
        run.font.size = Pt(22)
        run.font.color.rgb = DARK

        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run("Вариант 4")
        run.font.size = Pt(16)
        run.font.color.rgb = GRAY

        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(34)
        run = p.add_run("Анализ и оптимизация производительности\nмногопоточного парсера курсов валют")
        run.bold = True
        run.font.size = Pt(18)
        run.font.color.rgb = DARK

        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(16)
        run = p.add_run("проект currency-rate-parser")
        run.font.size = Pt(12)
        run.font.color.rgb = GRAY

        for _ in range(5):
            self.doc.add_paragraph()

        for text in [
            "Выполнил: Прибылов Василий (GitHub: dartmew)",
            "Проверил: Василий Москалев",
            "Репозиторий: github.com/dartmew/currency-rate-parser",
            "14 декабря 2026 г.",
        ]:
            p = self.doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(text)
            run.font.size = Pt(11)

    def abstract_and_contents(self):
        self.page_break()
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run("АННОТАЦИЯ")
        run.bold = True
        run.font.size = Pt(14)
        run.font.color.rgb = DARK

        self.p(
            "Работа посвящена измерению и оптимизации производительности многопоточного "
            "Spring Boot-приложения, которое загружает курсы валют ЦБ РФ, разбирает XML "
            "и сохраняет данные в H2. Исходная версия использовала synchronized-метод "
            "для всей загрузки, загружала все строки аналитики в heap и обходила их пятью "
            "parallelStream, не имела индексов и открывала файл лога на каждую запись."
        )
        self.p(
            "В рамках работы добавлены Actuator, Micrometer, Prometheus, Grafana, "
            "OpenTelemetry/Jaeger и JMH; реализованы bounded-пул потоков, single-flight "
            "через ConcurrentHashMap, агрегаты на стороне СУБД, индексы, короткая "
            "транзакция записи и асинхронное логирование. На синтетической БД из 100 000 "
            "строк и нагрузке JMeter получено: смешанный сценарий — 858,4 → 937,0 req/s, "
            "p95 26,00 → 6,00 мс; аналитика — 20,9 → 118,2 req/s, средняя задержка "
            "412,51 → 13,77 мс. JMH на 1000 валютах показал выигрыш parallelStream "
            "в 1,51 раза, но проигрыш на реальных 50 валютах; поэтому по умолчанию "
            "выбрана последовательная стратегия."
        )
        self.p(
            "Ключевые слова: Java, Spring Boot, Micrometer, Prometheus, Grafana, JMeter, "
            "JMH, JFR, Garbage Collection, OpenTelemetry, Jaeger, производительность."
        )

        self.page_break()
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run("СОДЕРЖАНИЕ")
        run.bold = True
        run.font.size = Pt(14)
        run.font.color.rgb = DARK

        contents = [
            "1. Введение",
            "2. Архитектура и границы ответственности",
            "3. Сбор метрик: Actuator, Micrometer, Prometheus",
            "4. Нагрузочное тестирование, Grafana и JMeter",
            "5. Транзакции, индексы и устранение N+1",
            "6. JMH: сравнение стратегий разбора XML",
            "7. Память, сборка мусора и профилирование JVM",
            "8. Распределённый трейсинг OpenTelemetry/Jaeger и логи",
            "9. Алгоритмическая сложность и выбор структур данных",
            "10. Выводы, ограничения и направления развития",
            "Список использованных источников",
            "Приложение А. Команды воспроизведения",
            "Приложение Б. Состав проекта и артефакты",
        ]
        for item in contents:
            p = self.doc.add_paragraph(item)
            p.paragraph_format.left_indent = Cm(0.8)
            p.paragraph_format.space_after = Pt(3)
            for run in p.runs:
                run.font.size = Pt(10.5)


def add_section_1(report: Report):
    report.page_break()
    report.h1("1. Введение")

    report.h2("1.1. Цель и задачи")
    report.p(
        "Цель работы — получить воспроизводимую картину производительности парсера "
        "курсов валют, найти узкие места многопоточной обработки, хранения и "
        "логирования и подтвердить улучшения измерениями. Объект исследования — "
        "учебный проект currency-rate-parser (вариант 4): Spring Boot-сервис, "
        "который периодически загружает XML с курсами ЦБ РФ, разбирает его и "
        "сохраняет в H2, а также предоставляет REST API для чтения и аналитики."
    )
    report.p("Для достижения цели решались следующие задачи:")
    report.numbered([
        "Подключить Spring Boot Actuator и Micrometer, открыть health/info/metrics, "
        "thread dump и HTTP-метрики; проинтерпретировать дамп потоков и HTTP-показатели.",
        "Настроить Prometheus и Grafana, провести нагрузочное тестирование реальных "
        "endpoint через Apache JMeter и измерить throughput и задержки.",
        "Добавить прикладные метрики (counter и timer с гистограммой), написать и "
        "запустить JMH-бенчмарки for/Stream/parallelStream, проанализировать GC и heap.",
        "Настроить OpenTelemetry/Jaeger, логирование этапов и корреляцию логов, "
        "разобрать сложность критических участков и применить принципы bounded contexts.",
        "Исправить найденные деградации: синхронизацию, N+1-удаление, отсутствие "
        "индексов, загрузку всех строк в аналитике, неограниченные очереди и кэш, "
        "дорогое логирование.",
    ])

    report.h2("1.2. Исходное состояние проекта")
    report.p(
        "Исходная версия соответствует коммиту d15f6b3 репозитория "
        "github.com/dartmew/currency-rate-parser. Приложение работало, но имело "
        "несколько типовых антипаттернов производительности, перечисленных в таблице 1. "
        "Часть из них была отмечена преподавателем ранее, часть выявлена при анализе кода."
    )
    report.table(
        "Таблица 1. Проблемы исходной версии и внесённые исправления",
        ["Проблема", "Последствие", "Исправление"],
        [
            [
                "synchronized fetchAndSaveRates()",
                "Все вызовы, включая асинхронные, выстраивались в очередь на мониторе объекта; "
                "во время сетевого ожидания блокировался весь парсинг",
                "Single-flight через ConcurrentHashMap<LocalDate, CompletableFuture>; "
                "блокировки на уровне объекта нет",
            ],
            [
                "findAll() + пять parallelStream() в /api/analytics",
                "Все строки попадали в heap; пять проходов и сортировка top-3 создавали "
                "нагрузку на CPU и GC, конкуренция за общий ForkJoinPool",
                "Проекции count/sum/avg/count(distinct), group by и top-3 выполняются в СУБД; "
                "в Java приходят только агрегаты и три строки",
            ],
            [
                "findByDate() + deleteAll(existing)",
                "SELECT и отдельный DELETE на каждую строку (N+1 на запись)",
                "Один bulk-DELETE и saveAll внутри короткой @Transactional-транзакции",
            ],
            [
                "Индексы только первичного ключа",
                "Точечный поиск по коду и дате и сортировка top-3 читали всю таблицу",
                "UNIQUE(currency_code, date), idx(date), idx(rate)",
            ],
            [
                "Executors.newFixedThreadPool(5) и LinkedBlockingQueue без границы",
                "Очередь могла расти до исчерпания heap; не было graceful shutdown",
                "ThreadPoolTaskExecutor: core=max=5, queue=100, AbortPolicy, "
                "waitForTasksToCompleteOnShutdown, awaitTermination=30 с",
            ],
            [
                "LoggingService: FileOutputStream на каждую строку, daemon-поток, "
                "неограниченная очередь",
                "Тяжёлый I/O на строку, риск исчерпания файловых дескрипторов и потери "
                "логов при остановке",
                "SLF4J + Logback RollingFileAppender и AsyncAppender с bounded queue 1024, "
                "neverBlock=true, ротацией и штатной остановкой",
            ],
            [
                "Неограниченный кэш CurrencyController",
                "Рост памяти без eviction и устаревшие данные после fetch",
                "Кэш удалён; точечный запрос идёт по уникальному индексу БД",
            ],
            [
                "System.out/System.err и отсутствие таймаута WebClient",
                "Нестандартный вывод, отсутствие контроля зависшего сетевого вызова",
                "SLF4J, MDC traceId/spanId; timeout(10 с) и block(15 с)",
            ],
        ],
        widths=[4.2, 6.2, 6.6],
        font_size=8.0,
    )

    report.h2("1.3. Стенд, данные и методика")
    report.p(
        "Все измерения выполнялись на одной машине. Это важно для интерпретации: "
        "JMeter, приложение и H2 делили процессор, поэтому абсолютные значения "
        "throughput пригодны для сравнения версий между собой, но не являются "
        "промышленным эталоном."
    )
    report.table(
        "Таблица 2. Параметры измерительного стенда",
        ["Компонент", "Параметр"],
        [
            ["ОС и CPU", "Windows 11, 16 логических CPU, файловая система NTFS"],
            ["JDK", "Eclipse Temurin 21.0.13.1+2-LTS, target release 17"],
            ["Spring Boot", "4.1.2, Spring Framework 7.0.10, Hibernate ORM 7.4.13"],
            ["БД", "H2 2.4.240, файловая БД в .work/perf, HikariCP maximumPoolSize=20"],
            ["JVM для нагрузочных тестов", "-Xms512m -Xmx2g, G1 GC"],
            ["JMeter", "Apache JMeter 5.6.3, non-GUI режим"],
            ["JMH", "1.37, AverageTime, 1 поток, 1 fork, 3 warmup + 10 measurement, 1 с/итерация"],
            ["Наблюдаемость", "Prometheus 3.17.0, Grafana 13.4.0, Jaeger 1.62.0, JFR и GC-лог"],
        ],
        widths=[4.6, 12.4],
        font_size=9,
    )

    report.p(
        "Нагрузочный набор данных — синтетическая БД из 100 000 строк: 100 валют "
        "на 1000 дат с 01.01.2023 по 26.09.2025, seed 4. Набор создан скриптом "
        "scripts/generate_perf_data.py и не является историческими курсами ЦБ; он нужен, "
        "чтобы сделать заметными стоимость сканирования таблицы, сортировки и загрузки "
        "всех сущностей. Реальный ответ ЦБ содержит около 50 валют, поэтому отдельно "
        "проверялся и парсинг реального XML (54 валюты на дату 14.12.2026)."
    )
    report.p(
        "Для честного сравнения в обеих версиях одинаковыми были: JDK, размер heap, "
        "пул H2, исходные 100 000 строк, сценарии JMeter и отключённый планировщик "
        "фоновой загрузки (чтобы внешний CBR не создавал независимую нагрузку). "
        "В baseline был добавлен только условный флаг отключения @Scheduled; "
        "optimized-версия дополнительно содержит Actuator и OpenTelemetry, то есть её "
        "результат уже включает накладные расходы наблюдаемости."
    )
    report.p(
        "JMeter-сценарии: mixed — 30 потоков на /api/answer и 30 на /api/rate, по 30 "
        "итераций на поток (1800 запросов), ramp-up 2 с; analytics — 10 потоков по 10 "
        "итераций (100 запросов). Для /api/rate использовались 2000 уникальных пар "
        "code/date из CSV, чтобы старый кэш контроллера не маскировал полное сканирование "
        "таблицы. Перед измерением выполнялся короткий прогрев. Ошибок HTTP в обоих "
        "финальных прогонах нет. Процентили считаются по правилам JMeter Statistics "
        "(тот же результат, что в HTML-отчёте JMeter); throughput — по интервалу от "
        "первого до последнего сэмпла."
    )

    report.h2("1.4. Ключевые результаты")
    report.table(
        "Таблица 3. Сводка основных результатов",
        ["Показатель", "Baseline", "Optimized", "Эффект"],
        [
            ["Mixed, throughput", "858,4 req/s", "937,0 req/s", "+9,2 %"],
            ["Mixed, p95", "26,00 мс", "6,00 мс", "−76,9 %"],
            ["/api/rate, p95", "30,95 мс", "5,00 мс", "−83,8 %"],
            ["Analytics, throughput", "20,9 req/s", "118,2 req/s", "×5,66 (+465,6 %)"],
            ["Analytics, средняя", "412,51 мс", "13,77 мс", "−96,7 %"],
            ["Analytics, p95", "599,45 мс", "180,90 мс", "−69,8 %"],
        ],
        widths=[5.0, 4.0, 4.0, 4.0],
        font_size=9,
    )
    report.p(
        "Главный качественный вывод: наибольший выигрыш дала не «магическая» "
        "многопоточность, а удаление лишней работы — загрузки всех строк в heap, "
        "N+1-удалений и полного сканирования по неуникальному условию. Многопоточные "
        "стратегии полезны только там, где объём работы оправдывает накладные расходы: "
        "на 50 валютах parallelStream проигрывает, на 1000 — выигрывает (раздел 6)."
    )


def add_section_2(report: Report):
    report.h1("2. Архитектура и границы ответственности")
    report.p(
        "Проект остаётся модульным монолитом, но внутри него явно выделены три области "
        "ответственности. Это компромисс: полноценное разделение на микросервисы "
        "добавило бы сетевые вызовы, отдельные БД и распределённые транзакции при "
        "небольшом объёме данных. При этом контракты и границы уже позволяют вынести "
        "часть приложения без переписывания модели."
    )
    report.figure(
        CHARTS / "architecture.png",
        "Рис. 1. Компоненты проекта и границы ответственности (модульный монолит)",
    )

    report.h2("2.1. Ingestion")
    report.p(
        "Контекст ingestion отвечает за получение и разбор внешнего XML. В него входят "
        "CbrRateSource (WebClient с таймаутами), CurrencyXmlParser (чистый разбор без "
        "зависимости от БД) и CurrencyParsingService (оркестрация, single-flight, "
        "Observation и прикладные метрики). Контроллер и планировщик — точки входа; "
        "сам слой не знает про схему БД и не открывает транзакцию на время сетевого "
        "вызова."
    )
    report.p(
        "Single-flight реализован через ConcurrentHashMap<LocalDate, CompletableFuture<FetchResult>>. "
        "Первый поток вставляет future и выполняет загрузку; остальные получают уже "
        "созданный future и ждут результат вместо запуска дублирующей работы. Это "
        "устраняет synchronized на всём методе, но сохраняет семантику «одна загрузка "
        "на дату». После завершения запись удаляется, а ошибка передаётся всем "
        "ожидающим через completeExceptionally."
    )

    report.h2("2.2. Rates / Storage")
    report.p(
        "Контекст rates владеет схемой currency_rates, инвариантом уникальности "
        "пары (currency_code, date), транзакционной записью и SQL-аналитикой. "
        "Ключевые компоненты: RatePersistenceService (граница @Transactional), "
        "CurrencyRateRepository (JPA и проекции), CurrencyAnalyticsService "
        "(read-only агрегаты)."
    )
    report.bullets([
        "id — BIGINT, первичный ключ с автоинкрементом;",
        "currency_code VARCHAR(16) NOT NULL, currency_name VARCHAR(128) NOT NULL;",
        "rate DOUBLE NOT NULL, daily_change DOUBLE NOT NULL, date DATE NOT NULL;",
        "UNIQUE (currency_code, date) — идемпотентность и защита от дублей;",
        "INDEX idx_currency_rates_date (date) — пагинация и выборки по дате;",
        "INDEX idx_currency_rates_rate (rate) — top-3 и фильтрация по порогу.",
    ])
    report.p(
        "Уникальность важна не только как ограничение целостности: она страхует "
        "ситуацию, когда два экземпляра приложения (в отличие от двух потоков одного "
        "процесса) одновременно попытаются записать одну дату. В одном процессе "
        "дополнительно работает single-flight; в распределённой системе понадобился бы "
        "распределённый lock, upsert или outbox-потребитель."
    )

    report.h2("2.3. Observability и API")
    report.p(
        "Actuator, ParserMetrics, OpenTelemetry и Logback — сквозной слой. Он не "
        "владеет бизнес-данными, но добавляет к запросам сквозной идентификатор "
        "трассировки, метрики этапов и структурированные записи. CurrencyController "
        "выполняет только валидацию параметров, вызов сервисов и формирование HTTP-ответа; "
        "он не содержит SQL-логики и не держит данные в собственном кэше."
    )
    report.h2("2.4. Принципы микросервисной архитектуры")
    report.bullets([
        "Bounded contexts: ingestion, rates и observability разделены по ответственности "
        "и по владению данными; у каждого контекста свой язык (XML/валидация против "
        "SQL/транзакций против метрик/трейсов).",
        "Data ownership: только rates обращается к таблице currency_rates; ingestion "
        "передаёт список сущностей через границу persistence-сервиса.",
        "Контракт: XML → список CurrencyRate; HTTP API — отдельный контракт с "
        "валидацией page/size/sort/date. Это позволяет заменить источник или "
        "хранилище, не меняя контроллер.",
        "Идемпотентность: уникальный ключ и single-flight; при выносе ingestion в "
        "отдельный сервис потребуется идемпотентный потребитель и outbox/event Contract.",
        "Наблюдаемость как платформенная возможность: метрики, трейсы и логи не "
        "загрязняют бизнес-код и могут быть централизованы в Prometheus/Grafana/Jaeger.",
        "Независимое развёртывание: в учебном монолите не требуется, но при росте "
        "частоты опроса CBR ingestion можно масштабировать отдельно от read-API, "
        "а rates — отдельно от парсера.",
    ])
    report.p(
        "Границы проведены на уровне пакетов и зависимостей, а не отдельных процессов. "
        "Вынос каждого контекста в отдельный сервис оправдан при независимом "
        "масштабировании и разных требованиях к надёжности; для текущего объёма "
        "монолит с явными границами проще и быстрее."
    )


def add_section_3(report: Report):
    report.h1("3. Сбор метрик: Actuator, Micrometer, Prometheus")
    report.h2("3.1. Actuator")
    report.p(
        "Подключён spring-boot-starter-actuator. В application.properties явно "
        "перечислены web-endpoints и включено ведение HTTP exchange history. "
        "health показывает состояние БД, диска, liveness/readiness; info содержит "
        "название, версию, вариант и владельца приложения."
    )
    report.table(
        "Таблица 4. Используемые endpoint Actuator",
        ["Endpoint", "Назначение"],
        [
            ["/actuator/health", "Агрегированный статус: H2, диск, liveness/readiness"],
            ["/actuator/info", "Метаданные приложения и версия"],
            ["/actuator/metrics", "Список метров и их измерения"],
            ["/actuator/metrics/http.server.requests", "HTTP count/time/max и теги method, uri, status"],
            ["/actuator/threaddump", "JSON-дамп всех потоков JVM"],
            ["/actuator/heapdump", "HPROF-дамп heap (учебно открыт, требует защиты в production)"],
            ["/actuator/httpexchanges", "Последние 100 HTTP-обменов"],
            ["/actuator/prometheus", "Prometheus-формат для scrape"],
        ],
        widths=[6.8, 10.2],
        font_size=8.8,
    )
    report.p(
        "Важно различать /actuator/metrics/http.server.requests (метрика с тегами и "
        "гистограммой) и /actuator/httpexchanges (журнал последних запросов). "
        "Первый используется для throughput/latency, второй — для оперативной диагностики "
        "конкретных ответов; ёмкость журнала ограничена 100 записями, чтобы не держать "
        "неограниченную историю в heap."
    )
    report.h2("3.2. HTTP-метрика")
    report.p(
        "Метрика http.server.requests автоматически получает гистограмму (в конфигурации "
        "включены percentiles-histogram и SLO 10 мс … 5 с). По снятому состоянию после "
        "серии прогонов: COUNT=3928, TOTAL_TIME=20,38 с, MAX=1,048 с; в тегах присутствуют "
        "uri /api/analytics, /api/answer, /api/rate/{code}/{date}, /api/fetch, "
        "/actuator/*, method GET/POST, status 200, outcome SUCCESS. Это позволяет "
        "построить throughput и p95 по каждому endpoint без изменения контроллера."
    )
    report.p(
        "В Prometheus-формате доступны http_server_requests_seconds_bucket, _count, _sum, "
        "_max. p95 считается функцией histogram_quantile по bucket-сериям; в Grafana "
        "используется именно она."
    )
    report.h2("3.3. Thread dump")
    report.p(
        "Дамп был снят через /actuator/threaddump во время асинхронного парсинга. "
        "Всего в JVM 68 потоков; распределение состояний приведено в таблице 5. "
        "Состояния BLOCKED и deadlock не обнаружены. Большинство http-nio потоков "
        "штатно ожидают задачу (Tomcat), reactor-http-nio — селекторы Netty, "
        "а parser-async-1 подтверждает, что парсинг исполняется управляемым пулом."
    )
    report.table(
        "Таблица 5. Состояния потоков в снятом thread dump",
        ["Состояние", "Количество", "Комментарий"],
        [
            ["RUNNABLE", "27", "включая поток, снимающий дамп, и селекторы Netty"],
            ["WAITING", "8", "в том числе parser-async-1 в пуле"],
            ["TIMED_WAITING", "33", "Tomcat-exec и фоновые потоки"],
            ["BLOCKED", "0", "мониторы не блокируют потоки"],
        ],
        widths=[4.0, 2.7, 10.3],
        font_size=9,
    )
    report.code(
        "TIMED_WAITING   http-nio-8080-exec-1..15\n"
        "WAITING         parser-async-1\n"
        "RUNNABLE        http-nio-8080-Acceptor\n"
        "RUNNABLE        reactor-http-nio-1..16\n"
        "BLOCKED         (нет)",
        size=8.2,
    )
    report.p(
        "Практический вывод: до исправления synchronized во время сетевого вызова "
        "остальные потоки стояли бы в BLOCKED на мониторе сервиса. Сейчас нет ни одного "
        "BLOCKED; ограничение параллелизма задаётся размером пула и очередью, а не "
        "глобальной блокировкой. Наличие parser-async-1 (а не новых безымянных Thread) "
        "подтверждает корректную работу bounded executor."
    )
    report.h2("3.4. Прикладные метрики")
    report.p(
        "Прикладные метрики описывают бизнес-события парсера и дополняют технические "
        "метрики JVM/HTTP. Они зарегистрированы в ParserMetrics."
    )
    report.table(
        "Таблица 6. Кастомные метрики Micrometer",
        ["Метрика", "Тип и теги", "Смысл"],
        [
            ["currency.parser.tasks", "Counter, result=success|error|coalesced",
             "Завершённые фактические парсинги и вызовы, присоединившиеся к текущему"],
            ["currency.parser.records", "Counter, result=saved|rejected",
             "Сколько записей реально сохранено и сколько отклонено разбором"],
            ["currency.parser.fetch", "Timer, outcome=success|error",
             "Полное время цикла загрузка → разбор → запись"],
            ["currency.parser.stage", "Timer, stage=download|parse|persist",
             "Время этапов; publishPercentileHistogram и SLO-границы"],
        ],
        widths=[4.6, 5.4, 7.0],
        font_size=8.5,
    )
    report.p(
        "Timer'ы регистрируются с publishPercentileHistogram и serviceLevelObjectives; "
        "в Prometheus это даёт bucket-серии для p95/p99. После двух фактических загрузок "
        "в снятом состоянии: tasks=2 (success), records=108 (saved), fetch MAX=1,043 с, "
        "stage MAX=0,915 с (download). Значения подтверждают, что основное время "
        "реального запроса уходит на сеть, а не на разбор."
    )
    report.h2("3.5. Prometheus")
    report.p(
        "Prometheus запускался локально с интервалом scrape 2 с. Конфигурация "
        "находится в infra/prometheus/prometheus-local.yml для локального запуска и "
        "в infra/prometheus/prometheus.yml для docker-compose. Проверка /api/v1/targets "
        "показала health=up для job currency-rate-parser."
    )
    report.code(
        "scrape_configs:\n"
        "  - job_name: currency-rate-parser\n"
        "    metrics_path: /actuator/prometheus\n"
        "    static_configs:\n"
        "      - targets: ['127.0.0.1:8080']   # в compose: ['app:8080']",
        size=8.3,
    )
    report.p(
        "Помимо прикладных метрик, Prometheus получает jvm_memory_used_bytes, "
        "jvm_gc_pause_seconds, jvm_gc_memory_allocated_bytes_total, executor_*, "
        "hikaricp_connections_* и spring_data_repository_invocations_seconds_*. "
        "Последние автоматически дали видимость медленного top-3-запроса, что "
        "использовано при добавлении индекса по rate."
    )


def add_section_4(report: Report):
    report.h1("4. Нагрузочное тестирование, Grafana и JMeter")
    report.figure(
        EVIDENCE / "grafana-dashboard-final.png",
        "Рис. 2. Grafana: финальный прогон optimized-версии (mixed, analytics, fetch)",
    )
    report.p(
        "Dashboard currency-parser-performance содержит 12 панелей: HTTP throughput и "
        "p95 по endpoint, ошибки, heap, GC pauses/overhead, parser tasks и stage p95, "
        "records saved/rejected, HikariCP, parserExecutor и среднюю задержку методов "
        "репозитория. На рисунке 2 виден финальный прогон: всплеск mixed-нагрузки, "
        "затем analytics, затем реальный fetch; одновременно отображаются heap, "
        "GC-паузы и активность parserExecutor."
    )
    report.h2("4.1. Сценарии")
    report.table(
        "Таблица 7. Параметры нагрузочных сценариев",
        ["Сценарий", "Потоки и запросы", "Цель"],
        [
            ["mixed", "30 потоков /api/answer + 30 потоков /api/rate, по 30 итераций; "
                      "1800 запросов; ramp 2 с",
             "Проверить чтение и точечный поиск под конкуренцией; CSV из 2000 уникальных пар "
             "исключает попадание в старый кэш"],
            ["analytics", "10 потоков, по 10 итераций; 100 запросов",
             "Измерить тяжёлую агрегацию по 100 000 строк и эффект переноса вычислений в СУБД"],
        ],
        widths=[3.2, 7.3, 6.5],
        font_size=8.5,
    )
    report.p(
        "JMeter-план mixed.jmx использует два Thread Group (answer и rate), "
        "CSV Data Set Config с 2000 уникальными парами code/date и HTTP Sampler'ы к "
        "реальным endpoint. analytics.jmx содержит один Thread Group. Оба плана "
        "запускались через jmeter.bat -n; результаты сохранены в JTL и HTML-отчёты "
        "в loadtest/results."
    )
    report.h2("4.2. Результаты")
    report.table(
        "Таблица 8. Результаты JMeter (0 ошибок в каждом прогоне)",
        ["Сценарий", "Версия", "Avg, мс", "p95, мс", "p99, мс", "req/s"],
        [
            ["mixed", "baseline", "10,41", "26,00", "51,98", "858,4"],
            ["mixed", "optimized", "3,07", "6,00", "9,00", "937,0"],
            ["analytics", "baseline", "412,51", "599,45", "662,82", "20,9"],
            ["analytics", "optimized", "13,77", "180,90", "205,99", "118,2"],
        ],
        widths=[3.2, 2.8, 2.6, 2.6, 2.6, 2.6],
        font_size=9,
    )
    report.p(
        "Смешанный сценарий: пропускная способность выросла на 9,2 %, средняя задержка "
        "снизилась на 70,5 %, p95 — на 76,9 %. Для точечного /api/rate p95 снизился "
        "с 30,95 до 5,00 мс (−83,8 %), что объясняется переходом от полного сканирования "
        "таблицы к уникальному индексу (currency_code, date). Для /api/answer p95 "
        "уменьшился с 13,0 до 7,0 мс за счёт индекса по date, удаления лишних аллокаций "
        "и меньшего числа обращений к БД."
    )
    report.p(
        "Сценарий аналитики дал наибольший эффект: throughput ×5,66, средняя задержка "
        "−96,7 %, p95 −69,8 %. В baseline каждый из 100 запросов загружал 100 000 "
        "сущностей в heap и пятью проходами parallelStream считал статистику; "
        "в optimized СУБД возвращает одну агрегатную строку, группировку по валютам и "
        "три верхние строки. При этом p95 optimized всё ещё выше p90 (6,9 мс): "
        "хвост образуют несколько запросов в начале конкурентного прогрева и "
        "одновременные сканирования H2. Это честно показывает, что 100%-ный выигрыш "
        "по среднему не означает отсутствие хвостовых задержек."
    )
    report.figure(
        CHARTS / "jmeter-latency.png",
        "Рис. 3. JMeter: средняя и p95-задержка до и после оптимизаций",
    )
    report.figure(
        CHARTS / "jmeter-throughput.png",
        "Рис. 4. JMeter: пропускная способность до и после оптимизаций",
    )
    report.p(
        "Важно, что optimized-прогон выполнялся с включёнными Actuator, Micrometer, "
        "Prometheus и OpenTelemetry, а baseline — без них. Это делает сравнение "
        "консервативным: выигрыш получен несмотря на дополнительную стоимость наблюдаемости."
    )

    report.h2("4.3. Итерация с индексом по rate")
    report.p(
        "Первый вариант optimized-версии уже использовал SQL-агрегаты, но top-3 "
        "выполнялся сортировкой по rate без индекса. Нагрузка выявила тяжёлый хвост: "
        "JMeter показывал p95 795,6 мс и среднюю 55,78 мс. После EXPLAIN и анализа "
        "Grafana был добавлен индекс idx_currency_rates_rate, и H2 переключил "
        "ORDER BY rate DESC LIMIT 3 на index sorted."
    )
    report.table(
        "Таблица 9. Эффект индекса по rate в optimized-версии",
        ["Метрика", "Без индекса rate", "С индексом rate"],
        [
            ["Analytics, средняя", "55,78 мс", "13,77 мс"],
            ["Analytics, p95", "795,60 мс", "180,90 мс"],
            ["Analytics, p99", "1008,32 мс", "205,99 мс"],
            ["Analytics, throughput", "79,8 req/s", "118,2 req/s"],
            ["Средняя latency findTopRates (Grafana)", "≈45 мс", "≈6 мс"],
        ],
        widths=[7.0, 5.0, 5.0],
        font_size=9,
    )
    report.p(
        "Этот эпизод показывает ценность цикла «измерил → объяснил → изменил → "
        "перепроверил»: без метрик и плана запроса добавление индекса выглядело бы "
        "преждевременной оптимизацией, а без повторного JMeter нельзя было бы "
        "утверждать, что хвост действительно уменьшился."
    )


def add_section_5(report: Report):
    report.h1("5. Транзакции, индексы и устранение N+1")
    report.h2("5.1. Короткая транзакция только вокруг записи")
    report.p(
        "Сетевой вызов CBR и разбор XML — длительные операции, которые не должны "
        "удерживать соединение и блокировки БД. Поэтому @Transactional вынесена в "
        "отдельный бин RatePersistenceService и охватывает только delete + saveAll + flush."
    )
    report.code(
        "@Service\n"
        "public class RatePersistenceService {\n"
        "    private final CurrencyRateRepository repository;\n\n"
        "    @Transactional\n"
        "    public int replaceRates(List<CurrencyRate> rates, LocalDate date) {\n"
        "        repository.deleteByDate(date);\n"
        "        List<CurrencyRate> saved = repository.saveAll(rates);\n"
        "        repository.flush();\n"
        "        return saved.size();\n"
        "    }\n"
        "}",
        size=8.4,
    )
    report.p(
        "Корректность обеспечивается тремя свойствами: транзакция короткая и не "
        "включает network I/O; при RuntimeException Hibernate откатывает и delete, "
        "и вставки; уникальное ограничение (currency_code, date) не даёт сохранить "
        "дубли даже при ошибке координации. Одновременные вызовы одной даты "
        "координируются single-flight внутри процесса, а базовая защита остаётся на "
        "уровне БД."
    )
    report.h2("5.2. N+1 при замене данных")
    report.p(
        "В исходной версии загрузка новых курсов выполняла repository.findByDate(today), "
        "а затем repository.deleteAll(existing). Это один SELECT и N отдельных DELETE "
        "(по одному на каждую из ~54 строк) — классический N+1 на уровне записи, "
        "который не виден в модели без ассоциаций. В новой версии используется один "
        "bulk-DELETE:"
    )
    report.code(
        "@Modifying(flushAutomatically = true, clearAutomatically = true)\n"
        "@Query(\"delete from CurrencyRate r where r.date = :date\")\n"
        "int deleteByDate(@Param(\"date\") LocalDate date);",
        size=8.4,
    )
    report.p(
        "В текущей модели нет связей ManyToOne/OneToMany, поэтому классического "
        "N+1 при чтении потребовался бы только после добавления ассоциаций. "
        "Аналитика, которая раньше загружала все строки и выполняла несколько проходов, "
        "переведена на агрегаты СУБД; это устраняет и N+1-подобную избыточную работу "
        "на уровне приложения. При развитии модели (например, связи валюты с "
        "номиналом/страной) нужно использовать JOIN FETCH/EntityGraph или проекции."
    )
    report.h2("5.3. Индексы и планы H2")
    report.p(
        "Сущность CurrencyRate объявляет уникальность и два индекса. H2 EXPLAIN "
        "подтверждает их использование: точечный поиск идёт по "
        "UK_CURRENCY_RATES_CODE_DATE_INDEX_B, а top-3 — по IDX_CURRENCY_RATES_RATE "
        "с пометкой index sorted."
    )
    report.code(
        "EXPLAIN SELECT * FROM CURRENCY_RATES\n"
        " WHERE CURRENCY_CODE='USD' AND DATE='2025-01-01';\n"
        "-- /* PUBLIC.UK_CURRENCY_RATES_CODE_DATE_INDEX_B: CURRENCY_CODE = 'USD'\n"
        "--      AND DATE = DATE '2025-01-01' */\n\n"
        "EXPLAIN SELECT * FROM CURRENCY_RATES ORDER BY RATE DESC LIMIT 3;\n"
        "-- /* PUBLIC.IDX_CURRENCY_RATES_RATE */\n"
        "-- ORDER BY 3 DESC FETCH FIRST 3 ROWS ONLY\n"
        "-- /* index sorted */",
        size=8.1,
    )
    report.p(
        "Агрегирующий запрос по-прежнему читает таблицу (tableScan), что ожидаемо: "
        "он считает count/sum/avg по всем строкам и возвращает одну строку. "
        "Ключевое отличие от baseline не в наличии индекса для этой агрегации, "
        "а в том, что 100 000 сущностей больше не материализуются в heap и не "
        "сортируются пятью Java-потоками. Полный текст планов и список индексов "
        "сохранены в docs/evidence/h2-explain.txt."
    )
    report.p(
        "Отдельно проверена схема optimized-БД: кроме первичного ключа присутствуют "
        "UNIQUE-индекс по (currency_code, date), IDX_CURRENCY_RATES_DATE и "
        "IDX_CURRENCY_RATES_RATE; в baseline был только PRIMARY_KEY_B. Это подтверждает, "
        "что сравнение JMeter действительно измеряло эффект индексов, а не только "
        "разницу в коде."
    )


def add_section_6(report: Report):
    report.h1("6. JMH: сравнение стратегий разбора XML")
    report.h2("6.1. Методика")
    report.p(
        "Чистый парсер CurrencyXmlParser вынесен из Spring-сервиса и не зависит от "
        "HTTP и БД, поэтому один и тот же код используется приложением и JMH. "
        "Бенчмарк CurrencyParsingBenchmark сравнивает полный разбор XML "
        "(Jsoup + маппинг) для стратегий FOR_LOOP, STREAM и PARALLEL_STREAM "
        "при 50 и 1000 валютах. Для 50 валют размер соответствует реальному ответу "
        "ЦБ; 1000 — искусственный нагрузочный профиль для проверки масштабирования."
    )
    report.p(
        "JMH 1.37, режим AverageTime, один поток, один fork, 3 warmup и 10 "
        "измерительных итераций по 1 с, вывод JSON и профилировщик GC. "
        "Запуск: ./scripts/run-jmh.ps1."
    )
    report.table(
        "Таблица 10. JMH: среднее время разбора, мкс/операция",
        ["Валют", "for loop", "Stream", "parallelStream"],
        [
            ["50", "94,96 ± 1,39", "96,38 ± 3,97", "105,83 ± 0,61"],
            ["1000", "1766,36 ± 17,56", "1810,38 ± 39,75", "1171,35 ± 13,68"],
        ],
        widths=[2.2, 4.8, 4.8, 4.8],
        font_size=9,
    )
    report.figure(
        CHARTS / "jmh-latency.png",
        "Рис. 5. JMH: время разбора XML для трёх стратегий",
    )
    report.p(
        "На 50 валютах последовательный for-loop и Stream практически равны "
        "(94,96 и 96,38 мкс), а parallelStream медленнее на 11,4 %. На 1000 валютах "
        "parallelStream, наоборот, быстрее for-loop в 1,51 раза (1171,35 против "
        "1766,36 мкс), но добавляет ~8 % аллокаций и использует общий ForkJoinPool JVM."
    )
    report.table(
        "Таблица 11. JMH: аллокации по gc.alloc.rate.norm",
        ["Валют", "for loop, МБ/оп", "Stream, МБ/оп", "parallelStream, МБ/оп"],
        [
            ["50", "0,23", "0,23", "0,24"],
            ["1000", "3,32", "3,32", "3,59"],
        ],
        widths=[2.2, 4.8, 4.8, 4.8],
        font_size=9,
    )
    report.figure(
        CHARTS / "jmh-allocation.png",
        "Рис. 6. JMH: аллокации при разборе XML",
    )
    report.p(
        "При 1000 валютах разница в аллокациях между for/Stream и parallelStream "
        "составляет около 0,28 МБ на операцию (3,76 против 3,48 МБ), что соответствует "
        "накладным расходам ForkJoin-задач и промежуточных контейнеров. Для реального "
        "профиля ЦБ это не окупается: 50 элементов слишком малы, чтобы загрузка "
        "нескольких ядер перекрыла стоимость разветвления. Поэтому в "
        "application.properties по умолчанию выбрано app.parser.strategy=FOR_LOOP."
    )


def add_section_7(report: Report):
    report.h1("7. Память, сборка мусора и профилирование JVM")
    report.h2("7.1. Настройка JVM и инструменты")
    report.p(
        "Приложение запускалось с G1 GC и ограничением heap: -Xms512m -Xmx2g. "
        "Для анализа использовались JFR (Flight Recorder, профиль profile), "
        "GC-лог (-Xlog:gc*), jcmd (heap info, class histogram, heap dump) и "
        "Actuator-метрики. VisualVM подключается к тому же JVM по JMX:"
    )
    report.code(
        "java -Xms512m -Xmx2g \\\n"
        "  -Dcom.sun.management.jmxremote \\\n"
        "  -Dcom.sun.management.jmxremote.port=9010 \\\n"
        "  -Dcom.sun.management.jmxremote.rmi.port=9010 \\\n"
        "  -Dcom.sun.management.jmxremote.authenticate=false \\\n"
        "  -Dcom.sun.management.jmxremote.ssl=false \\\n"
        "  -jar target/Parser-0.0.1-SNAPSHOT.jar",
        size=8.0,
    )
    report.p(
        "В VisualVM выбирается File → Add JMX Connection → localhost:9010; далее доступны "
        "Monitor (CPU, heap, threads), Sampler и Heap Dump. На рис. 7 приведён реальный "
        "снимок VisualVM 2.2.2 для этого приложения: видны пики CPU, heap, GC activity, "
        "Classes и Threads во время серии HTTP-запросов /api/answer и /api/analytics."
    )
    report.figure(
        EVIDENCE / "visualvm-monitor.png",
        "Рис. 7. VisualVM 2.2.2: Monitor приложения под HTTP-нагрузкой",
    )
    report.p(
        "Для воспроизводимого набора артефактов дополнительно использованы JFR и jcmd: "
        "они дают те же классы данных (паузы, аллокации, гистограмму объектов) и "
        "запускаются в CLI."
    )
    report.h2("7.2. JFR и GC-лог")
    report.p(
        "JFR-запись длилась 18 с и включала mixed-нагрузку, analytics и реальный fetch. "
        "Получено 5 GC-пауз общей длительностью 34,4 мс; средняя 6,89 мс, "
        "максимальная 20,2 мс. В GC-логе за 86 с зафиксировано 16 young-пауз и "
        "ни одной Full GC; в окне нагрузки и fetch — 4 young-паузы суммарно около "
        "30,0 мс, максимальная 8,7 мс. При heap до 2 ГБ и фактическом использовании "
        "около 340 МБ запас велик."
    )
    report.table(
        "Таблица 12. Память и GC: фактические наблюдения",
        ["Метрика", "Значение"],
        [
            ["JFR-запись", "18 с, G1 Young + G1 Old"],
            ["JFR GC-паузы", "5 пауз, суммарно 34,4 мс, avg 6,89 мс, max 20,2 мс"],
            ["GC-лог", "16 young-пауз, 0 Full GC; в нагрузке 4 паузы ≈ 30,0 мс, max 8,7 мс"],
            ["Heap до/после GC", "26–74 МБ после GC; jcmd heap_info: used ≈ 340 МБ, total 512 МБ"],
            ["JFR: топ аллокаций", "Instant 34,24 %, byte[] 21,62 %, H2 ValueRow 5,95 %, Long 5,89 %"],
            ["jcmd heap dump", "HPROF 115 330 154 байт, снят за 0,195 с"],
        ],
        widths=[5.2, 11.8],
        font_size=8.7,
    )
    report.figure(
        CHARTS / "gc-pauses.png",
        "Рис. 8. GC-лог: паузы G1 и heap после сборки мусора",
    )
    report.p(
        "В окне 21–30 с (затенено) видны четыре young-паузы; они приходятся на "
        "JMeter-нагрузку и реальный fetch. После нагрузки heap после GC стабилизируется "
        "в районе 58–74 МБ и не растёт монотонно. Это согласуется с отсутствием "
        "утечки: объекты парсинга короткоживущие, а долгоживущие структуры — это "
        "кэши H2, метаданные классов и фреймворка."
    )
    report.h2("7.3. Какие объекты занимают память")
    report.p(
        "Гистограмма классов после нагрузки (jcmd GC.class_histogram) показывает, что "
        "большую часть занимают байтовые буферы, строки и инфраструктурные таблицы, "
        "а не сущности CurrencyRate. Верхние строки приведены в таблице 13."
    )
    report.table(
        "Таблица 13. Верхние классы в heap-гистограмме (после нагрузки)",
        ["Класс", "Экземпляров", "Байт"],
        [
            ["[B (byte[])", "158 147", "18 049 360"],
            ["java.lang.String", "147 646", "3 543 504"],
            ["java.lang.Class", "27 306", "3 220 088"],
            ["[Ljava.lang.Object;", "39 948", "2 885 104"],
            ["ConcurrentHashMap$Node", "89 141", "2 852 512"],
            ["java.lang.reflect.Method", "27 236", "2 396 768"],
        ],
        widths=[7.0, 4.5, 5.5],
        font_size=9,
    )
    report.p(
        "Прикладной разбор 54 валют выделяет порядка 0,24–0,26 МБ за операцию "
        "(JMH для 50 валют), то есть влияние самого парсера на GC мало по сравнению "
        "с обработкой HTTP и H2-выборками. Основной выигрыш по памяти дала не "
        "«оптимизация парсера», а отказ от загрузки 100 000 сущностей в каждом "
        "запросе /api/analytics. JFR allocation sampling также показывает преобладание "
        "служебных объектов: Instant (timestamps/наблюдаемость), byte[] (буферы), "
        "H2 ValueRow/ValueDouble (строки результата)."
    )
    report.h2("7.4. Heap dump и как с ним работать")
    report.p(
        "Дамп был получен штатным jcmd GC.heap_dump и отдельно проверен вызовом "
        "/actuator/heapdump. Для анализа в VisualVM достаточно открыть .hprof через "
        "File → Open; в CLI можно получить гистограмму классов командой "
        "jcmd <pid> GC.class_histogram или построить дамп и сравнить две точки. "
        "В учебном комплекте полный .hprof не включён из-за размера 115 МБ; "
        "команды воспроизведения даны в приложении А."
    )
    report.code(
        "jcmd <pid> GC.heap_dump C:/work/optimized-heap.hprof\n"
        "jcmd <pid> GC.class_histogram\n"
        "jcmd <pid> GC.heap_info\n"
        "curl.exe -o heap.hprof http://127.0.0.1:8080/actuator/heapdump",
        size=8.2,
    )


def add_section_8(report: Report):
    report.h1("8. Распределённый трейсинг OpenTelemetry/Jaeger и логи")
    report.h2("8.1. Настройка")
    report.p(
        "Подключён spring-boot-starter-opentelemetry (Micrometer Tracing bridge для "
        "OpenTelemetry и OTLP-экспортёр). В application.properties задан OTLP/HTTP "
        "endpoint http://localhost:4318/v1/traces и sampling probability 1.0 для "
        "учебной демонстрации. Дублирующий OTLP-экспорт метрик отключён, чтобы "
        "метрики не отправлялись одновременно в Prometheus и Jaeger. Jaeger 1.62.0 "
        "поднят локально (порты 4318/16686), в docker-compose — сервис jaeger."
    )
    report.h2("8.2. Иерархия span'ов")
    report.p(
        "HTTP-серверные span'ы создаются автоматически, а этапы парсинга размечены "
        "Micrometer Observation: parser.fetch → parser.download → вложенный HTTP GET, "
        "parser.parse, parser.persist. На реальном синхронном запросе /api/fetch "
        "получилась следующая длительность (мс):"
    )
    report.bullets([
        "http POST /api/fetch — 1048,59;",
        "parser.fetch — 1042,59;",
        "parser.download — 915,14 (вложенный http GET — 886,49);",
        "parser.parse — 54,47;",
        "parser.persist — 70,70.",
    ])
    report.figure(
        EVIDENCE / "jaeger-trace-cropped.png",
        "Рис. 9. Jaeger: диаграмма /api/fetch с дочерними span'ами этапов парсинга",
    )
    report.p(
        "Диаграмма показывает, что 87 % времени занимает загрузка XML; разбор и запись "
        "в БД — десятки миллисекунд. Для асинхронного вызова /api/fetch/async "
        "трассировка сохранила тот же trace ID и шесть span'ов (включая parser.fetch), "
        "то есть ContextPropagatingTaskDecorator корректно перенёс контекст в "
        "parser-async-поток. Это подтверждает, что распределённый трейсинг не "
        "обрывается на границе пула."
    )
    report.h2("8.3. Логи и корреляция")
    report.p(
        "Логи пишутся через SLF4J в RollingFileAppender (logs/currency-parser.log) "
        "и в консоль. В шаблон добавлены MDC-поля [traceId,spanId], поэтому запись "
        "этапа можно сопоставить с трейсом Jaeger. Пример из фактического лога:"
    )
    report.code(
        "2026-12-14 21:15:40.682 INFO [http-nio-8080-exec-4] "
        "[9b78818c6925dc840abe88e9b45b526a,7b51b1849290b10e] "
        "U.P.service.CurrencyParsingService - Парсинг завершён: сохранено=54, "
        "отклонено=0, длительность=1042 мс",
        size=8.0,
    )
    report.p(
        "Асинхронная запись реализована через Logback AsyncAppender с bounded queue "
        "1024 и neverBlock=true. В отличие от исходного LoggingService, файл не "
        "открывается на каждую строку, очередь ограничена, ротация и корректная "
        "остановка обеспечиваются Logback/Spring Boot. Компромисс осознан: при "
        "переполнении очереди события отбрасываются, но это лучше, чем рост heap "
        "до OOM и блокировка потоков парсинга."
    )


def add_section_9(report: Report):
    report.h1("9. Алгоритмическая сложность и выбор структур данных")
    report.p(
        "Критические участки анализировались с точки зрения времени, памяти и "
        "конкуренции. Основные решения сведены в таблицу 14."
    )
    report.table(
        "Таблица 14. Сложность и структуры данных до и после",
        ["Участок", "Baseline", "Optimized", "Эффект"],
        [
            ["Синхронизация загрузки",
             "synchronized на весь метод; монитор объекта",
             "ConcurrentHashMap + CompletableFuture; putIfAbsent O(1) в среднем",
             "нет глобальной блокировки; лидер один, ждут future"],
            ["Точечный курс",
             "полный проход по таблице O(N) на промахе кэша; кэш без границы",
             "B-tree unique index O(log N); без кэша",
             "предсказуемая память и актуальность"],
            ["Аналитика",
             "O(N) heap + 5 проходов O(N) + сортировка O(N log N)",
             "SQL count/sum/avg за один проход O(N), в Java O(1) результата; "
             "top-3 по индексу O(log N + k)",
             "память приложения O(1), меньше аллокаций и GC"],
            ["Замена курсов",
             "SELECT + N отдельных DELETE (N+1)",
             "один bulk-DELETE за O(1) round-trip",
             "убрана квадратичная по числу строк сетевая работа"],
            ["Top-3",
             "сортировка всех N сущностей O(N log N)",
             "индекс rate + ORDER BY ... FETCH FIRST 3 O(log N + k)",
             "хвост аналитики снижен"],
            ["Очередь парсинга",
             "неограниченная очередь LinkedBlockingQueue",
             "queue=100, AbortPolicy, bounded executor",
             "память ограничена, перегрузка видна как отказ"],
            ["Лог",
             "файл открывается на строку; очередь без границы",
             "AsyncAppender queue=1024, neverBlock",
             "I/O не блокирует парсинг; очередь ограничена"],
            ["Разбор XML",
             "parallelStream по 50 элементам",
             "FOR_LOOP по умолчанию; parallelStream для больших батчей",
             "на профиле ЦБ меньше накладных расходов"],
        ],
        widths=[3.4, 4.8, 5.4, 3.4],
        font_size=7.6,
    )
    report.h2("9.1. ConcurrentHashMap вместо synchronized Map")
    report.p(
        "ConcurrentHashMap использует сегментированную/CAS-конкурентность: чтение и "
        "вставка в разные bucket'ы не сериализуются глобальным монитором. "
        "Collections.synchronizedMap и synchronized-метод блокируют весь объект даже "
        "тогда, когда потоки работают с разными датами. В нашем single-flight "
        "критическая операция — только putIfAbsent; сама сетевая загрузка выполняется "
        "вне блокировки одним лидером."
    )
    report.code(
        "CompletableFuture<FetchResult> own = new CompletableFuture<>();\n"
        "CompletableFuture<FetchResult> running = inFlight.putIfAbsent(date, own);\n"
        "if (running != null) {\n"
        "    metrics.taskCoalesced();\n"
        "    return running.join();\n"
        "}\n"
        "try { ... } finally { inFlight.remove(date, own); }",
        size=8.2,
    )
    report.p(
        "Сложность операций с map — O(1) в среднем, память — O(число одновременно "
        "идущих загрузок), то есть фактически O(1) для одной даты. После завершения "
        "запись удаляется. В многопроцессной среде такая map не является распределённой; "
        "там нужны уникальный ключ, upsert или распределённая координация."
    )
    report.h2("9.2. Хеш-таблицы и B-tree индексы")
    report.p(
        "Точечный поиск по (currency_code, date) без индекса — O(N) по B-tree-таблице "
        "H2; с уникальным индексом — O(log N) по B-tree плюс доступ к строке. "
        "Индекс по rate превращает сортировку top-3 из O(N log N) в упорядоченный "
        "проход индекса O(log N + k). Для count/sum/avg SQL всё равно читает N строк "
        "(O(N)), но делает это внутри СУБД и не переносит N объектов в Java-heap; "
        "память приложения — O(1). Это ключевой обмен: время O(N) остаётся, а "
        "память и аллокации в JVM радикально уменьшаются."
    )
    report.h2("9.3. Очереди и параллелизм")
    report.p(
        "LinkedBlockingQueue без аргументов имеет ёмкость Integer.MAX_VALUE; при "
        "медленном потребителе она растёт до исчерпания heap. Bounded queue даёт "
        "O(1) на put/take, но фиксирует память; перегрузка должна обрабатываться "
        "явно (отказ, backpressure, деградация). Аналогично parallelStream даёт "
        "O(N/P) по времени, но платит O(N/P) накладных аллокаций и конкуренцией за "
        "общий ForkJoinPool. JMH показал, что при N=50 выигрыша нет, а при N=1000 "
        "он есть; поэтому выбор стратегии должен быть обоснован размером батча."
    )
    report.h2("9.4. Bounded contexts и микросервисные принципы")
    report.p(
        "Границы ingestion/rates/observability уменьшают связность: парсер не знает "
        "о схеме БД, аналитика не знает об XML, контроллер не содержит SQL. "
        "В распределённой версии ingestion мог бы публиковать событие RateBatchReady "
        "в outbox, а rates — идемпотентно применять его по ключу (code, date). "
        "Observability остаётся платформенным слоем с единым сбором метрик и "
        "сквозной трассировкой. Для текущего проекта этого не требуется, но "
        "контракт и инварианты уже позволяют такой переход."
    )


def add_section_10(report: Report):
    report.h1("10. Выводы, ограничения и направления развития")
    report.h2("10.1. Выводы по критериям")
    report.numbered([
        "Actuator и Micrometer внедрены: health/info/metrics, /actuator/threaddump, "
        "http.server.requests и httpexchanges доступны; дамп потоков "
        "проанализирован (68 потоков, 0 BLOCKED, parser-async-1), HTTP-метрики "
        "показывают реальные endpoint и ошибки.",
        "Prometheus и Grafana настроены, dashboard из 12 панелей визуализирует "
        "throughput, p95, GC, heap, Hikari, executor и этапы парсинга. JMeter "
        "подтвердил снижение задержек и рост throughput; транзакция записи короткая "
        "и декларативная, индексы подтверждены EXPLAIN.",
        "Кастомные counter/timer с гистограммой внедрены; JMH показал, что "
        "parallelStream выгоден на 1000 валютах, но проигрывает на 50; выбран "
        "FOR_LOOP для реального профиля. GC-анализ показал низкое давление GC, "
        "мало пауз и отсутствие Full GC.",
        "OpenTelemetry/Jaeger строит иерархию этапов и сохраняет контекст в async; "
        "логи коррелируют по traceId/spanId. Сложность критических участков "
        "снижена за счёт ConcurrentHashMap, B-tree индексов, агрегатов СУБД и "
        "bounded-структур; принципы bounded contexts применены на уровне пакетов "
        "и контрактов.",
    ])
    report.h2("10.2. Ограничения")
    report.bullets([
        "Данные синтетические: 100 000 строк получены генератором, а не исторической "
        "выгрузкой ЦБ. Абсолютные числа для реальной БД будут зависеть от её размера, "
        "типа индексов и дисковой подсистемы.",
        "H2 — встраиваемая БД; в PostgreSQL накладные расходы на соединения, "
        "блокировки и планировщик могут отличаться. Однако выигрыш от индексов, "
        "агрегатов и отсутствия загрузки всех строк сохранится.",
        "Один хост: JMeter, приложение и БД делили 16 логических CPU. Это занижает "
        "пиковый throughput по сравнению с распределённым стендом и искажает "
        "абсолютные числа.",
        "Optimized включал Actuator/Prometheus/OpenTelemetry с sampling 1.0, а "
        "baseline — нет; выигрыш получен несмотря на дополнительные накладные "
        "расходы, но сравнение не является «чистым» по инфраструктуре.",
        "Single-flight локален для JVM; для нескольких экземпляров нужны "
        "распределённая блокировка/upsert/outbox. Уникальное ограничение БД уже "
        "обеспечивает защиту от дублей, но не от лишних загрузок.",
        "JFR/JMH дают доверительные интервалы и зависят от JIT/GC-фазы; "
        "результаты 10 итераций JMH — оценка, а не гарантия для всех JVM.",
    ])
    report.h2("10.3. Направления развития")
    report.bullets([
        "Перейти на PostgreSQL с партиционированием по date и покрывающим индексом "
        "для аналитики; проверить EXPLAIN на реальных объёмах.",
        "Вынести ingestion в отдельный сервис с outbox/идемпотентным потребителем, "
        "оставив rates владельцем БД; добавить distributed tracing на границе.",
        "Настроить снижение sampling в production (например, 1–10 %) и OTel Collector; "
        "подключить алерты Prometheus по p95, error rate и GC overhead.",
        "Добавить Caffeine-кэш с TTL и максимальным размером для горячих "
        "точечных запросов, инвалидацию по fetch и метрики hit/miss.",
        "Провести распределённый нагрузочный тест (k6/Gatling/JMeter в нескольких "
        "агентах), отделить генератор нагрузки от приложения, измерить saturation.",
        "Для аналитики рассмотреть материализованные представления/периодические "
        "агрегаты, если объём вырастет; для API — PagedModel и контрактные тесты.",
    ])
    report.p(
        "Итог: вариант 4 выполнен — от сбора метрик и профилирования до "
        "доказательных оптимизаций, распределённой трассировки и архитектурного "
        "обоснования. Наибольший эффект дало устранение лишней работы с данными: "
        "аналитика ускорилась в 5,66 раза по throughput и на 96,7 % по средней "
        "задержке, а парсер получил предсказуемое поведение без глобальной "
        "синхронизации и неограниченных очередей."
    )


def add_sources(report: Report):
    report.page_break()
    report.h1("Список использованных источников")
    sources = [
        "Spring Boot Reference Documentation. Actuator: endpoints, metrics, observability. "
        "URL: https://docs.spring.io/spring-boot/reference/actuator/ (дата обращения: 14.12.2026).",
        "Spring Boot Reference Documentation. OpenTelemetry and tracing. "
        "URL: https://docs.spring.io/spring-boot/reference/actuator/observability.html "
        "(дата обращения: 14.12.2026).",
        "Micrometer Documentation. URL: https://docs.micrometer.io/micrometer/reference/ "
        "(дата обращения: 14.12.2026).",
        "Prometheus Documentation. URL: https://prometheus.io/docs/ (дата обращения: 14.12.2026).",
        "Grafana Documentation. URL: https://grafana.com/docs/grafana/latest/ "
        "(дата обращения: 14.12.2026).",
        "OpenTelemetry Documentation. URL: https://opentelemetry.io/docs/ "
        "(дата обращения: 14.12.2026).",
        "Jaeger Documentation. URL: https://www.jaegertracing.io/docs/ "
        "(дата обращения: 14.12.2026).",
        "OpenJDK. Java Microbenchmark Harness (JMH). URL: https://github.com/openjdk/jmh "
        "(дата обращения: 14.12.2026).",
        "Apache JMeter User Manual. URL: https://jmeter.apache.org/usermanual/ "
        "(дата обращения: 14.12.2026).",
        "H2 Database Engine Documentation. URL: https://www.h2database.com/html/main.html "
        "(дата обращения: 14.12.2026).",
        "JEP 328: Flight Recorder. URL: https://openjdk.org/jeps/328 "
        "(дата обращения: 14.12.2026).",
        "Goetz B. et al. Java Concurrency in Practice. Addison-Wesley, 2006.",
        "Hibernate ORM 7 Documentation. URL: https://hibernate.org/orm/documentation/ "
        "(дата обращения: 14.12.2026).",
        "Spring Data JPA Reference Documentation. URL: "
        "https://docs.spring.io/spring-data/jpa/reference/ (дата обращения: 14.12.2026).",
    ]
    for index, text in enumerate(sources, 1):
        p = report.doc.add_paragraph(f"{index}. {text}")
        p.paragraph_format.left_indent = Cm(0.7)
        p.paragraph_format.first_line_indent = Cm(-0.7)
        for run in p.runs:
            run.font.size = Pt(9.5)


def add_appendix_a(report: Report):
    report.page_break()
    report.h1("Приложение А. Команды воспроизведения")
    report.h2("А.1. Сборка и тесты")
    report.code("cd currency-rate-parser\n.\\mvnw.cmd clean test\n.\\mvnw.cmd spring-boot:run", size=8.6)
    report.p("Ожидается 17 тестов и BUILD SUCCESS. Для JMH:")
    report.code(".\\scripts\\run-jmh.ps1 -WarmupIterations 3 -MeasurementIterations 10", size=8.5)
    report.h2("А.2. Нагрузочная БД и JMeter")
    report.code(
        "python scripts/generate_perf_data.py\n"
        "java -jar target\\Parser-0.0.1-SNAPSHOT.jar ^\n"
        "  --spring.profiles.active=perf ^\n"
        "  --spring.datasource.url=\"jdbc:h2:file:C:/work/rates\" ^\n"
        "  --spring.jpa.hibernate.ddl-auto=create ^\n"
        "  --spring.jpa.defer-datasource-initialization=true ^\n"
        "  --spring.sql.init.mode=always ^\n"
        "  --spring.sql.init.data-locations=file:C:/work/seed-data.sql\n\n"
        "cd loadtest\n"
        "jmeter -n -t mixed.jmx ^\n"
        "  -Jthreads=30 -Jloops=30 -Jramp=2 -Jport=8080 -l result.jtl -e -o html-report\n"
        "jmeter -n -t analytics.jmx ^\n"
        "  -Jthreads=10 -Jloops=10 -Jramp=1 -Jport=8080 -l result.jtl -e -o html-report",
        size=7.4,
    )
    report.p(
        "Для запуска используйте jmeter из PATH (или полный путь к jmeter.bat). "
        "Для baseline берётся исходный коммит d15f6b3 с условным отключением планировщика; "
        "для optimized — текущий проект."
    )
    report.h2("А.3. Наблюдаемость")
    report.code(
        "cd infra\n"
        "docker compose up -d --build\n"
        "curl.exe http://localhost:8080/actuator/health\n"
        "curl.exe http://localhost:8080/actuator/threaddump -o threaddump.json\n"
        "curl.exe http://localhost:8080/actuator/heapdump -o heap.hprof",
        size=8.4,
    )
    report.h2("А.4. JFR, GC-лог и heap")
    report.code(
        "java -Xms512m -Xmx2g "
        "-Xlog:gc*:file=.work/gc/optimized-gc.log:time,uptime,level,tags \\\n"
        "  -XX:StartFlightRecording=filename=.work/optimized.jfr,settings=profile,duration=120s \\\n"
        "  -jar target/Parser-0.0.1-SNAPSHOT.jar\n\n"
        "jcmd <pid> JFR.stop name=1\n"
        "jfr view gc-pauses .work/optimized.jfr\n"
        "jfr view allocation-by-class .work/optimized.jfr\n"
        "jcmd <pid> GC.class_histogram\n"
        "jcmd <pid> GC.heap_dump .work/optimized-heap.hprof",
        size=7.5,
    )


def add_appendix_b(report: Report):
    report.page_break()
    report.h1("Приложение Б. Состав проекта и артефакты")
    report.p(
        "Итоговый комплект находится в репозитории currency-rate-parser. Исходный код, "
        "отчёт, презентация, нагрузочные тесты и конфигурация наблюдаемости лежат в "
        "его каталогах."
    )
    report.bullets([
        "корень репозитория — исходный код, pom.xml, Dockerfile, README, benchmark и "
        "run-jmh.ps1;",
        "docs/README.md — карта материалов по пяти требованиям проверки;",
        "docs/PERFORMANCE_CONCLUSIONS.md — краткие выводы до/после;",
        "docs/SETUP_JVM_VISUALVM_MICROMETER_PROMETHEUS.md — настройка JVM, VisualVM, "
        "Micrometer и Prometheus;",
        "docs/evidence — скриншоты Grafana/VisualVM/Jaeger, JSON thread/heap-метрик, JFR, "
        "GC-лог, class histogram, JMH-результаты, H2 EXPLAIN, Jaeger-трейсы;",
        "docs/charts — архитектурная схема и графики JMH/JMeter/GC;",
        "loadtest — JMX-планы, rate-lookup.csv, JTL, HTML-отчёты и сводка JMeter;",
        "infra — prometheus-local.yml, prometheus.yml, Grafana provisioning и dashboard, "
        "docker-compose.yml;",
        "scripts — генерация данных, анализ JMeter, графики, архитектурная схема;",
        "presentation — итоговая презентация;",
        "docs/Итоговый_отчет_вариант_4.docx и .pdf — этот отчёт.",
    ])
    report.table(
        "Таблица 15. Основные артефакты и их назначение",
        ["Артефакт", "Назначение"],
        [
            ["docs/README.md", "Карта материалов для проверки"],
            ["docs/PERFORMANCE_CONCLUSIONS.md", "Краткие выводы до/после"],
            ["docs/SETUP_JVM_VISUALVM_MICROMETER_PROMETHEUS.md", "Отчёт по настройке инструментов"],
            ["docs/evidence/grafana-dashboard-final.png", "Скриншот Grafana за финальный прогон"],
            ["docs/evidence/jaeger-trace.png", "Диаграмма /api/fetch в Jaeger"],
            ["docs/evidence/visualvm-monitor.png", "VisualVM Monitor под нагрузкой"],
            ["docs/evidence/jcmd-class-histogram.txt", "Гистограмма heap после нагрузки"],
            ["docs/evidence/optimized-gc.log", "Полный GC-лог G1"],
            ["docs/evidence/optimized.jfr", "JFR-запись под нагрузкой"],
            ["docs/evidence/jmh-result.json", "Сырые результаты JMH"],
            ["loadtest/results/*/html-report/", "Официальные HTML-отчёты JMeter"],
            ["infra/grafana/dashboards/currency-parser.json", "Provisioned dashboard"],
        ],
        widths=[8.4, 8.6],
        font_size=8.7,
    )
    report.p(
        "Репозиторий: https://github.com/dartmew/currency-rate-parser. "
        "Скриншоты и отчёты подготовлены 14.12.2026; дедлайн задания — 26.12.2026."
    )


def main():
    report = Report()
    report.title_page()
    report.abstract_and_contents()
    add_section_1(report)
    add_section_2(report)
    add_section_3(report)
    add_section_4(report)
    add_section_5(report)
    add_section_6(report)
    add_section_7(report)
    add_section_8(report)
    add_section_9(report)
    add_section_10(report)
    add_sources(report)
    add_appendix_a(report)
    add_appendix_b(report)
    report.doc.save(OUTPUT)
    print("Report written")


if __name__ == "__main__":
    main()
