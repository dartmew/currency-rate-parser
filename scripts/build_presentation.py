# -*- coding: utf-8 -*-
"""Сборка итоговой презентации PPTX."""
from __future__ import annotations

from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
EVIDENCE = DOCS / "evidence"
CHARTS = DOCS / "charts"
OUTPUT = ROOT / "presentation" / "Итоговая_презентация_вариант_4.pptx"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

NAVY = RGBColor(0x0B, 0x1F, 0x3A)
NAVY2 = RGBColor(0x15, 0x3B, 0x5E)
MID = RGBColor(0x2F, 0x55, 0x97)
BLUE = RGBColor(0x3B, 0x82, 0xF6)
TEAL = RGBColor(0x17, 0x8F, 0x72)
TEAL_LIGHT = RGBColor(0xD1, 0xFA, 0xE5)
ORANGE = RGBColor(0xF5, 0x9E, 0x0B)
ORANGE_LIGHT = RGBColor(0xFE, 0xF3, 0xC7)
BLUE_LIGHT = RGBColor(0xDB, 0xEA, 0xFE)
BG = RGBColor(0xF7, 0xF9, 0xFC)
TEXT = RGBColor(0x18, 0x22, 0x30)
MUTED = RGBColor(0x5B, 0x67, 0x78)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xE5, 0xE7, 0xEB)


class Deck:
    def __init__(self):
        self.prs = Presentation()
        self.prs.core_properties.author = "Прибылов Василий (dartmew)"
        self.prs.core_properties.title = "Управление производительностью приложений — вариант 4"
        self.prs.core_properties.subject = "currency-rate-parser: анализ и оптимизация производительности"
        self.prs.slide_width = Inches(13.333)
        self.prs.slide_height = Inches(7.5)
        self.blank = self.prs.slide_layouts[6]
        self.total = 16

    @staticmethod
    def _set_text(frame, text, size, color, bold=False, font="Calibri", align=PP_ALIGN.LEFT,
                  line_spacing=1.0, space_after=0, anchor=MSO_ANCHOR.TOP, margins=0.03):
        frame.clear()
        frame.word_wrap = True
        frame.vertical_anchor = anchor
        frame.margin_left = Inches(margins)
        frame.margin_right = Inches(margins)
        frame.margin_top = Inches(margins)
        frame.margin_bottom = Inches(margins)
        lines = str(text).split("\n")
        for index, line in enumerate(lines):
            paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
            paragraph.alignment = align
            paragraph.line_spacing = line_spacing
            paragraph.space_after = Pt(space_after)
            run = paragraph.add_run()
            run.text = line
            run.font.name = font
            run.font.size = Pt(size)
            run.font.bold = bold
            run.font.color.rgb = color

    def text(self, slide, text, left, top, width, height, size=18, color=TEXT, bold=False,
             font="Calibri", align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=1.0,
             margins=0.03):
        box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
        self._set_text(box.text_frame, text, size, color, bold, font, align, line_spacing,
                       anchor=anchor, margins=margins)
        return box

    def bullets(self, slide, items, left, top, width, height, size=17, color=TEXT,
                space_after=9, line_spacing=1.05, bullet="•"):
        box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
        frame = box.text_frame
        frame.clear()
        frame.word_wrap = True
        frame.margin_left = Inches(0.04)
        frame.margin_right = Inches(0.04)
        frame.margin_top = Inches(0.02)
        for index, item in enumerate(items):
            paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
            paragraph.space_after = Pt(space_after)
            paragraph.line_spacing = line_spacing
            run = paragraph.add_run()
            run.text = f"{bullet} {item}"
            run.font.name = "Calibri"
            run.font.size = Pt(size)
            run.font.color.rgb = color
        return box

    def rect(self, slide, left, top, width, height, fill, line=None, radius=True, shape=None):
        if shape is None:
            shape = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
        shp = slide.shapes.add_shape(shape, Inches(left), Inches(top), Inches(width), Inches(height))
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
        if line is None:
            shp.line.fill.background()
        else:
            shp.line.color.rgb = line
            shp.line.width = Pt(1)
        shp.shadow.inherit = False
        if radius and shp.adjustments:
            try:
                shp.adjustments[0] = 0.08
            except Exception:
                pass
        return shp

    def card(self, slide, left, top, width, height, title, body, accent=TEAL,
             fill=WHITE, title_size=17, body_size=13, line=None):
        self.rect(slide, left, top, width, height, fill, line=line or LIGHT_GRAY)
        self.rect(slide, left, top, 0.08, height, accent, radius=False)
        self.text(slide, title, left + 0.22, top + 0.16, width - 0.35, 0.4,
                  size=title_size, color=TEXT, bold=True)
        self.text(slide, body, left + 0.22, top + 0.62, width - 0.35, height - 0.72,
                  size=body_size, color=MUTED, line_spacing=1.03)

    def header(self, slide, kicker, title):
        self.text(slide, kicker.upper(), 0.62, 0.28, 11.9, 0.28, size=10, color=TEAL, bold=True)
        self.text(slide, title, 0.6, 0.55, 12.1, 0.65, size=27, color=NAVY, bold=True)
        self.rect(slide, 0.65, 1.22, 1.45, 0.055, TEAL, radius=False)

    def footer(self, slide, number):
        self.rect(slide, 0.6, 7.08, 12.13, 0.012, LIGHT_GRAY, radius=False)
        self.text(slide, "Вариант 4 · 14.12.2026 · currency-rate-parser", 0.62, 7.14, 9.0, 0.22,
                  size=9, color=MUTED)
        self.text(slide, f"{number} / {self.total}", 11.25, 7.14, 1.45, 0.22, size=9, color=MUTED,
                  align=PP_ALIGN.RIGHT)

    def notes(self, slide, text):
        slide.notes_slide.notes_text_frame.text = text

    def new_slide(self, background=BG):
        slide = self.prs.slides.add_slide(self.blank)
        fill = slide.background.fill
        fill.solid()
        fill.fore_color.rgb = background
        return slide

    def picture(self, slide, path, left, top, max_width, max_height, border=False):
        image_width, image_height = Image.open(path).size
        scale = min(max_width / image_width, max_height / image_height)
        width = image_width * scale
        height = image_height * scale
        if border:
            self.rect(slide, left - 0.05, top - 0.05, width + 0.1, height + 0.1, WHITE, line=LIGHT_GRAY)
        pic = slide.shapes.add_picture(str(path), Inches(left), Inches(top),
                                       width=Inches(width), height=Inches(height))
        return width, height

    def table(self, slide, left, top, width, height, headers, rows, col_widths=None,
              font_size=12, header_size=12):
        table_shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(left), Inches(top),
                                             Inches(width), Inches(height))
        table = table_shape.table
        if col_widths:
            for index, value in enumerate(col_widths):
                table.columns[index].width = Inches(value)
        for index, header in enumerate(headers):
            cell = table.cell(0, index)
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY
            self._set_text(cell.text_frame, header, header_size, WHITE, bold=True,
                           align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        for row_index, row in enumerate(rows, 1):
            for col_index, value in enumerate(row):
                cell = table.cell(row_index, col_index)
                cell.fill.solid()
                cell.fill.fore_color.rgb = WHITE if row_index % 2 else RGBColor(0xF1, 0xF5, 0xFA)
                self._set_text(cell.text_frame, str(value), font_size, TEXT,
                               align=PP_ALIGN.CENTER if col_index else PP_ALIGN.LEFT,
                               anchor=MSO_ANCHOR.MIDDLE)
        return table

    def bg_circles(self, slide):
        self.rect(slide, 9.7, -2.1, 5.2, 5.2, NAVY2, radius=True)
        self.rect(slide, 11.6, 3.9, 3.4, 3.4, RGBColor(0x0F, 0x3B, 0x4C), radius=True)

    def build(self):
        self._title_slide()
        self._problem_slide()
        self._architecture_slide()
        self._changes_slide()
        self._observability_slide()
        self._thread_slide()
        self._grafana_slide()
        self._jmeter_method_slide()
        self._jmeter_result_slide()
        self._rate_index_slide()
        self._jmh_slide()
        self._gc_slide()
        self._telemetry_slide()
        self._complexity_slide()
        self._conclusions_slide()
        self._final_slide()
        self.prs.save(OUTPUT)

    def _title_slide(self):
        slide = self.new_slide(NAVY)
        self.bg_circles(slide)
        self.text(slide, "УПРАВЛЕНИЕ ПРОИЗВОДИТЕЛЬНОСТЬЮ ПРИЛОЖЕНИЙ", 0.9, 0.65, 11.6, 0.35,
                  size=13, color=RGBColor(0xA7, 0xD8, 0xCB), bold=True)
        self.text(slide, "ИТОГОВАЯ РАБОТА", 0.9, 1.25, 8.0, 0.7, size=20, color=WHITE, bold=True)
        self.text(slide, "Вариант 4", 0.9, 1.9, 6.0, 0.6, size=23, color=RGBColor(0xF7, 0xC9, 0x5B),
                  bold=True)
        self.text(slide, "Анализ и оптимизация\nпроизводительности\nмногопоточного парсера\nкурсов валют",
                  0.9, 2.75, 8.7, 2.15, size=35, color=WHITE, bold=True, line_spacing=1.0)
        self.text(slide, "Прибылов Василий · currency-rate-parser", 0.9, 5.5, 8.5, 0.35, size=17,
                  color=RGBColor(0xC9, 0xD5, 0xE3))
        self.text(slide, "14 декабря 2026 г. · GitHub: dartmew/currency-rate-parser", 0.9, 5.92,
                  9.5, 0.35, size=13, color=RGBColor(0x9F, 0xB3, 0xC8))
        self.rect(slide, 0.9, 6.75, 2.0, 0.06, TEAL, radius=False)
        self.notes(slide, "Приветствие. Цель доклада — показать полный цикл: наблюдаемость, измерение, "
                          "поиск узких мест, оптимизация и повторная проверка на проекте variant 4.")

    def _problem_slide(self):
        slide = self.new_slide()
        self.header(slide, "Исходная версия", "Где терялась производительность")
        self.card(slide, 0.6, 1.55, 3.95, 2.75, "synchronized на всю загрузку",
                  "Сетевой вызов выполняется под монитором объекта. Все остальные вызовы — "
                  "включая async — ждут, пока один поток общается с ЦБ.", accent=BLUE)
        self.card(slide, 4.7, 1.55, 3.95, 2.75, "100 000 строк в heap",
                  "findAll() + пять parallelStream() в /api/analytics. На каждый запрос — "
                  "все сущности, пять проходов и сортировка top-3.", accent=TEAL)
        self.card(slide, 8.8, 1.55, 3.95, 2.75, "N+1 и полное сканирование",
                  "findByDate + deleteAll: DELETE на каждую строку. Точечный поиск и сортировка "
                  "top-3 не имеют индексов.", accent=ORANGE)
        self.rect(slide, 0.6, 4.65, 12.15, 1.15, RGBColor(0xFF, 0xFF, 0xFF), line=LIGHT_GRAY)
        self.text(slide, "Плюс: FileOutputStream на каждую строку лога, неограниченная очередь, "
                         "кэш без eviction, System.out/err, отсутствие таймаута WebClient.",
                  0.9, 4.83, 11.5, 0.78, size=16, color=TEXT)
        self.text(slide, "В optimized-версии каждый пункт закрыт и подтверждён измерением.",
                  0.9, 6.02, 11.5, 0.35, size=14, color=TEAL, bold=True)
        self.footer(slide, 2)
        self.notes(slide, "Три группы проблем: конкуренция, лишняя работа с памятью/БД, "
                          "неограниченные ресурсы и тяжёлое логирование. Все они были видны в коде "
                          "и ранее отмечены преподавателем.")

    def _architecture_slide(self):
        slide = self.new_slide()
        self.header(slide, "Архитектура", "Три границы ответственности")
        self.picture(slide, CHARTS / "architecture.png", 0.45, 1.5, 8.5, 4.75)
        self.text(slide, "Ingestion", 9.25, 1.55, 3.3, 0.35, size=18, color=TEAL, bold=True)
        self.text(slide, "WebClient + XML parser + single-flight. Не знает про схему БД.",
                  9.25, 1.92, 3.3, 0.9, size=14, color=MUTED)
        self.text(slide, "Rates / Storage", 9.25, 2.95, 3.3, 0.35, size=18, color=TEAL, bold=True)
        self.text(slide, "@Transactional, индексы, агрегаты и владение таблицей.",
                  9.25, 3.32, 3.3, 0.9, size=14, color=MUTED)
        self.text(slide, "Observability", 9.25, 4.35, 3.3, 0.35, size=18, color=ORANGE, bold=True)
        self.text(slide, "Actuator, Micrometer, OTel, логи. Сквозной слой, а не бизнес-логика.",
                  9.25, 4.72, 3.3, 0.95, size=14, color=MUTED)
        self.text(slide, "Модульный монолит с явными контрактами: ingestion и rates можно вынести "
                         "в сервисы без переписывания модели.",
                  9.25, 5.95, 3.3, 0.8, size=12, color=MUTED, line_spacing=1.0)
        self.footer(slide, 3)
        self.notes(slide, "Bounded contexts: ingestion, rates, observability. Single-flight локален "
                          "для JVM; в распределённой системе понадобится unique/upsert или outbox.")

    def _changes_slide(self):
        slide = self.new_slide()
        self.header(slide, "Оптимизации", "Что именно изменено")
        self.card(slide, 0.6, 1.5, 5.9, 1.8, "Single-flight вместо synchronized",
                  "ConcurrentHashMap<LocalDate, CompletableFuture> — один лидер, остальные ждут результат.",
                  accent=BLUE, body_size=13)
        self.card(slide, 6.75, 1.5, 5.9, 1.8, "SQL-агрегаты вместо всех строк",
                  "count/sum/avg, group by и top-3 считает СУБД; в Java — только результат.",
                  accent=TEAL, body_size=13)
        self.card(slide, 0.6, 3.5, 5.9, 1.8, "Короткая @Transactional",
                  "deleteByDate + saveAll + flush; bulk-DELETE вместо N+1; UNIQUE(code,date).",
                  accent=TEAL, body_size=13)
        self.card(slide, 6.75, 3.5, 5.9, 1.8, "Bounded resources",
                  "Пул 5/5/100, graceful shutdown; Logback AsyncAppender 1024; таймауты WebClient.",
                  accent=ORANGE, body_size=13)
        self.rect(slide, 0.6, 5.55, 12.05, 1.0, RGBColor(0xEC, 0xFD, 0xF5), line=RGBColor(0xA7, 0xF3, 0xD0))
        self.text(slide, "Дополнительно: удалён неограниченный кэш, добавлены индексы date и rate, "
                         "валидация API и MDC traceId/spanId.",
                  0.85, 5.73, 11.5, 0.65, size=14.5, color=TEXT)
        self.footer(slide, 4)
        self.notes(slide, "Ключевой сдвиг: не добавлять потоки, а убирать лишнюю работу. "
                          "Индекс по rate появился после измерения хвоста top-3.")

    def _observability_slide(self):
        slide = self.new_slide()
        self.header(slide, "Actuator + Micrometer", "Наблюдаемость включена в приложение")
        self.text(slide, "Actuator", 0.65, 1.42, 4.5, 0.35, size=17, color=TEAL, bold=True)
        self.text(
            slide,
            "/actuator/health\n/actuator/info\n/actuator/metrics/http.server.requests\n"
            "/actuator/threaddump\n/actuator/heapdump\n/actuator/httpexchanges\n"
            "/actuator/prometheus",
            0.65, 1.82, 5.1, 3.2, size=13, color=TEXT, font="Consolas", line_spacing=1.25,
        )
        self.text(slide, "Кастомные метрики", 6.25, 1.42, 6.1, 0.35, size=17, color=TEAL, bold=True)
        self.card(slide, 6.25, 1.85, 2.95, 1.35, "tasks", "result=success | error | coalesced",
                  accent=BLUE, title_size=15, body_size=12)
        self.card(slide, 9.4, 1.85, 2.95, 1.35, "records", "result=saved | rejected",
                  accent=TEAL, title_size=15, body_size=12)
        self.card(slide, 6.25, 3.35, 2.95, 1.35, "fetch", "Timer: outcome=success | error",
                  accent=ORANGE, title_size=15, body_size=12)
        self.card(slide, 9.4, 3.35, 2.95, 1.35, "stage", "Timer: download | parse | persist",
                  accent=TEAL, title_size=15, body_size=12)
        self.rect(slide, 0.65, 5.15, 11.95, 1.25, RGBColor(0xFF, 0xFF, 0xFF), line=LIGHT_GRAY)
        self.text(slide, "Факт после прогонов: http.server.requests — 3 928 запросов, max 1,048 с; "
                         "parser — 2 задачи, 108 записей; fetch max 1,043 с; stage download max 0,915 с.",
                  0.9, 5.35, 11.4, 0.75, size=14.5, color=TEXT)
        self.footer(slide, 5)
        self.notes(slide, "Actuator даёт технические метрики, ParserMetrics — бизнес-разрез. "
                          "Фактические значения показывают, что основное время реального fetch — сеть, "
                          "а не парсинг.")

    def _thread_slide(self):
        slide = self.new_slide()
        self.header(slide, "Thread dump", "68 потоков, BLOCKED = 0")
        self.picture(slide, CHARTS / "thread-states.png", 0.55, 1.5, 5.6, 4.0)
        self.text(slide, "Что важно", 6.55, 1.45, 5.5, 0.35, size=17, color=TEAL, bold=True)
        self.bullets(
            slide,
            [
                "parser-async-1 в WAITING — работает ограниченный пул, а не новые Thread;",
                "Tomcat-exec и reactor-http-nio ждут штатно; deadlock и BLOCKED не обнаружены;",
                "до исправления synchronized конкуренты стояли бы в BLOCKED на мониторе сервиса;",
                "HTTP-метрика даёт count/sum/max и теги uri, method, status.",
            ],
            6.55, 1.85, 5.95, 3.35, size=15.5, color=TEXT, space_after=12,
        )
        self.rect(slide, 6.55, 5.15, 5.95, 1.05, NAVY, radius=True)
        self.text(slide, "68 потоков  ·  27 RUNNABLE  ·  8 WAITING  ·  33 TIMED_WAITING  ·  0 BLOCKED",
                  6.73, 5.36, 5.6, 0.6, size=13, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
        self.footer(slide, 6)
        self.notes(slide, "Дамп снят через Actuator во время async-парсинга. Отсутствие BLOCKED — "
                          "прямое следствие удаления synchronized. /actuator/httpexchanges ограничен 100 записями.")

    def _grafana_slide(self):
        slide = self.new_slide()
        self.header(slide, "Grafana", "Что видно на дашборде")
        self.picture(slide, EVIDENCE / "grafana-dashboard-slide.png", 0.55, 1.35, 11.8, 4.75)
        self.rect(slide, 0.65, 6.15, 3.8, 0.55, RGBColor(0xE8, 0xF0, 0xFE), radius=True)
        self.text(slide, "HTTP throughput / p95", 0.8, 6.27, 3.5, 0.3, size=13, color=MID, bold=True)
        self.rect(slide, 4.6, 6.15, 3.8, 0.55, RGBColor(0xEC, 0xFD, 0xF5), radius=True)
        self.text(slide, "GC pauses & heap", 4.75, 6.27, 3.5, 0.3, size=13, color=TEAL, bold=True)
        self.rect(slide, 8.55, 6.15, 4.05, 0.55, ORANGE_LIGHT, radius=True)
        self.text(slide, "Parser tasks & stages", 8.7, 6.27, 3.7, 0.3, size=13, color=RGBColor(0x9A, 0x5B, 0x00), bold=True)
        self.footer(slide, 7)
        self.notes(slide, "Финальный прогон: mixed, analytics и fetch. Дашборд из 12 панелей показывает "
                          "HTTP, GC, heap, Hikari, parser executor и latency репозиториев.")

    def _jmeter_method_slide(self):
        slide = self.new_slide()
        self.header(slide, "Apache JMeter 5.6.3", "Как измеряли")
        cards = [
            ("100 000", "строк в H2\n100 валют × 1000 дат", BLUE, BLUE_LIGHT),
            ("60", "потоков в mixed\n30 answer + 30 rate", TEAL, TEAL_LIGHT),
            ("100", "запросов analytics\n10 потоков × 10 итераций", ORANGE, ORANGE_LIGHT),
            ("0", "HTTP-ошибок\nв обоих финальных прогонах", TEAL, TEAL_LIGHT),
        ]
        for index, (number, label, color, fill) in enumerate(cards):
            left = 0.6 + index * 3.08
            self.rect(slide, left, 1.55, 2.85, 1.75, fill, line=color)
            self.text(slide, number, left + 0.15, 1.68, 2.55, 0.65, size=31, color=color,
                      bold=True, align=PP_ALIGN.CENTER)
            self.text(slide, label, left + 0.12, 2.4, 2.62, 0.65, size=11.5, color=TEXT,
                      align=PP_ALIGN.CENTER, line_spacing=1.0)
        self.text(slide, "Одинаковые условия", 0.65, 3.72, 4.0, 0.35, size=16, color=TEAL, bold=True)
        self.bullets(
            slide,
            [
                "одна и та же БД, JDK, Xms/Xmx, пул H2 и сценарии;",
                "CSV из 2000 уникальных пар code/date — старый кэш не маскирует full scan;",
                "короткий прогрев; процентили по формулам JMeter HTML-отчёта;",
                "optimized включает Actuator и OTel — сравнение консервативное.",
            ],
            0.65, 4.1, 6.2, 2.4, size=14, color=TEXT, space_after=8,
        )
        self.rect(slide, 7.2, 3.72, 5.4, 2.55, WHITE, line=LIGHT_GRAY)
        self.text(slide, "Baseline", 7.45, 3.9, 2.0, 0.35, size=17, color=MID, bold=True)
        self.text(slide, "исходный коммит d15f6b3\n+ только отключение планировщика", 7.45, 4.28, 4.8, 0.8,
                  size=13, color=MUTED)
        self.text(slide, "Optimized", 7.45, 5.15, 2.4, 0.35, size=17, color=TEAL, bold=True)
        self.text(slide, "single-flight, SQL-агрегаты, индексы, bounded-очереди, observability",
                  7.45, 5.52, 4.8, 0.7, size=13, color=MUTED)
        self.footer(slide, 8)
        self.notes(slide, "Данные синтетические, но детерминированные. Важно, что baseline тоже "
                          "без фонового планировщика, иначе сравнение было бы нечестным.")

    def _jmeter_result_slide(self):
        slide = self.new_slide()
        self.header(slide, "Результаты JMeter", "Задержка и пропускная способность")
        self.picture(slide, CHARTS / "jmeter-latency.png", 0.55, 1.35, 7.2, 2.7)
        self.picture(slide, CHARTS / "jmeter-throughput.png", 0.55, 4.2, 7.2, 2.45)
        self.table(
            slide, 8.05, 1.5, 4.65, 2.6,
            ["Сценарий", "Avg", "p95", "req/s"],
            [
                ["base mixed", "10,41", "26,00", "858,4"],
                ["opt mixed", "3,07", "6,00", "937,0"],
                ["base analytics", "412,51", "599,45", "20,9"],
                ["opt analytics", "13,77", "180,90", "118,2"],
            ],
            col_widths=[1.55, 0.95, 0.95, 1.1], font_size=10.5, header_size=10.5,
        )
        self.rect(slide, 8.05, 4.35, 4.65, 2.35, RGBColor(0xEC, 0xFD, 0xF5), line=RGBColor(0xA7, 0xF3, 0xD0))
        self.text(slide, "Что изменилось", 8.3, 4.5, 4.2, 0.35, size=16, color=TEAL, bold=True)
        self.bullets(
            slide,
            [
                "Mixed: +9,2 % throughput, p95 −76,9 %;",
                "/api/rate p95: 30,95 → 5,00 мс;",
                "Analytics: ×5,66 throughput, avg −96,7 %;",
                "Ошибок — 0.",
            ],
            8.3, 4.9, 4.2, 1.65, size=13, color=TEXT, space_after=4,
        )
        self.footer(slide, 9)
        self.notes(slide, "Основной эффект — в аналитике: вместо загрузки 100k сущностей в heap "
                          "СУБД возвращает агрегаты. Mixed улучшился умеренно, но хвост и средняя "
                          "задержка заметно ниже.")

    def _rate_index_slide(self):
        slide = self.new_slide()
        self.header(slide, "Оптимизация по измерению", "Индекс rate: 795,6 → 180,9 мс p95")
        self.text(slide, "01", 0.65, 1.4, 1.2, 0.6, size=32, color=BLUE, bold=True)
        self.text(slide, "Измерили", 1.55, 1.45, 4.0, 0.35, size=17, color=TEXT, bold=True)
        self.text(slide, "Первый optimized-прогон: analytics p95 795,6 мс, 79,8 req/s.",
                  1.55, 1.82, 5.2, 0.55, size=14, color=MUTED)
        self.text(slide, "02", 0.65, 2.58, 1.2, 0.6, size=32, color=ORANGE, bold=True)
        self.text(slide, "Объяснили", 1.55, 2.63, 4.0, 0.35, size=17, color=TEXT, bold=True)
        self.text(slide, "EXPLAIN: top-3 сортирует 100k строк; в Grafana findTopRates ≈ 45 мс.",
                  1.55, 3.0, 5.3, 0.55, size=14, color=MUTED)
        self.text(slide, "03", 0.65, 3.76, 1.2, 0.6, size=32, color=TEAL, bold=True)
        self.text(slide, "Исправили", 1.55, 3.81, 4.0, 0.35, size=17, color=TEXT, bold=True)
        self.text(slide, "idx_currency_rates_rate; H2: index sorted для ORDER BY rate DESC LIMIT 3.",
                  1.55, 4.18, 5.35, 0.75, size=14, color=MUTED)
        self.rect(slide, 0.65, 5.15, 6.1, 1.35, RGBColor(0xEC, 0xFD, 0xF5), line=RGBColor(0xA7, 0xF3, 0xD0))
        self.text(slide, "Контрольный результат", 0.9, 5.3, 5.6, 0.35, size=16, color=TEAL, bold=True)
        self.text(slide, "Analytics p95 795,60 → 180,90 мс; throughput 79,8 → 118,2 req/s; "
                         "findTopRates ≈ 45 → 6 мс.", 0.9, 5.68, 5.6, 0.65,
                  size=13, color=TEXT, line_spacing=1.0)
        self.table(
            slide, 7.2, 1.48, 5.4, 3.5,
            ["Метрика", "Без rate", "С rate"],
            [
                ["Analytics avg", "55,78 мс", "13,77 мс"],
                ["Analytics p95", "795,60 мс", "180,90 мс"],
                ["Analytics p99", "1008,32 мс", "205,99 мс"],
                ["Throughput", "79,8 req/s", "118,2 req/s"],
                ["findTopRates", "≈45 мс", "≈6 мс"],
            ],
            col_widths=[1.8, 1.7, 1.6], font_size=12, header_size=12,
        )
        self.text(slide, "Итог к baseline: analytics ×5,66, avg −96,7 %.", 7.2, 5.35, 5.3, 0.4,
                  size=16, color=TEAL, bold=True)
        self.footer(slide, 10)
        self.notes(slide, "Это пример цикла «измерили — объяснили — изменили — перепроверили». "
                          "Индекс rate появился не из общих рекомендаций, а из хвоста p95 и EXPLAIN.")

    def _jmh_slide(self):
        slide = self.new_slide()
        self.header(slide, "JMH 1.37", "parallelStream: только для больших батчей")
        self.picture(slide, CHARTS / "jmh-latency.png", 0.5, 1.35, 6.4, 2.45)
        self.picture(slide, CHARTS / "jmh-allocation.png", 0.5, 3.95, 6.4, 2.45)
        self.text(slide, "Вывод для профиля ЦБ", 7.2, 1.42, 5.3, 0.35, size=16, color=TEAL, bold=True)
        self.bullets(
            slide,
            [
                "50 валют: for 95 мкс, parallel 106 мкс — медленнее на 11 %;",
                "1000 валют: parallel 1171 мкс против 1766 — ×1,51;",
                "Аллокации: 3,59 против 3,32 МБ/оп — +8 %;",
                "Общий ForkJoinPool: параллельный разбор маленького ответа мешает другим запросам.",
            ],
            7.2, 1.82, 5.5, 2.7, size=14.5, color=TEXT, space_after=10,
        )
        self.card(slide, 7.2, 4.55, 5.4, 1.4, "Выбор по умолчанию",
                  "app.parser.strategy=FOR_LOOP — 50–54 валюты для ЦБ. "
                  "Для 1000+ элементов стратегия может быть параллельной.",
                  accent=TEAL, title_size=14.5, body_size=12.5)
        self.footer(slide, 11)
        self.notes(slide, "JMH с GC-профилировщиком. Важно не просто «parallel быстрее», а то, "
                          "что выигрыш зависит от N. Реальный профиль ЦБ — около 50 валют.")

    def _gc_slide(self):
        slide = self.new_slide()
        self.header(slide, "JFR + GC-лог", "Память и GC: парсинг не создаёт давления")
        self.picture(slide, CHARTS / "gc-pauses.png", 0.5, 1.4, 7.0, 2.65)
        cards = [
            ("5 пауз / 18 с", "JFR: суммарно 34,4 мс, avg 6,89, max 20,2", BLUE),
            ("16 young · 0 Full", "GC-лог за 86 с; в нагрузке 4 паузы ≈ 30 мс", TEAL),
            ("26–74 МБ", "heap после GC; used ≈ 340 МБ при Xmx 2 ГБ", ORANGE),
        ]
        for index, (number, text, color) in enumerate(cards):
            top = 1.4 + index * 0.93
            self.rect(slide, 7.75, top, 4.9, 0.8, WHITE, line=LIGHT_GRAY)
            self.rect(slide, 7.75, top, 0.08, 0.8, color, radius=False)
            self.text(slide, number, 7.95, top + 0.07, 1.85, 0.38, size=18, color=color, bold=True)
            self.text(slide, text, 9.75, top + 0.08, 2.75, 0.62, size=10.5, color=MUTED, line_spacing=1.0)
        self.rect(slide, 0.55, 4.38, 7.0, 1.15, RGBColor(0xFF, 0xFF, 0xFF), line=LIGHT_GRAY)
        self.text(slide, "JFR allocation sampling", 0.75, 4.48, 4.0, 0.3, size=13, color=TEAL, bold=True)
        self.text(slide, "Instant 34,2 %  ·  byte[] 21,6 %  ·  H2 ValueRow 6,0 %  ·  Long 5,9 %",
                  0.75, 4.82, 6.6, 0.35, size=13, color=TEXT)
        self.text(slide, "Heap histogram: byte[] 18,0 МБ · String 3,5 МБ · Class 3,2 МБ. "
                         "VisualVM Monitor — docs/evidence/visualvm-monitor.png; JFR/jcmd — в evidence.",
                  0.75, 5.15, 6.6, 0.35, size=11.5, color=MUTED)
        self.card(slide, 7.75, 4.38, 4.9, 1.55, "Парсинг 54 валют",
                  "≈0,24–0,26 МБ на операцию (JMH). Основное давление — служебные объекты "
                  "HTTP/БД и наблюдаемости, а не список CurrencyRate.",
                  accent=TEAL, title_size=14.5, body_size=12)
        self.footer(slide, 12)
        self.notes(slide, "G1 GC, Xms512m/Xmx2g. JFR и GC-лог показывают низкое давление, "
                          "отсутствие Full GC. Heap dump и class histogram — в evidence.")

    def _telemetry_slide(self):
        slide = self.new_slide()
        self.header(slide, "OpenTelemetry → Jaeger", "Видно, где на самом деле уходит время")
        self.picture(slide, EVIDENCE / "jaeger-trace-cropped.png", 0.55, 1.32, 11.5, 3.0)
        timings = [
            ("1,049 с", "http POST /api/fetch", BLUE),
            ("0,915 с", "parser.download", ORANGE),
            ("54 мс", "parser.parse", TEAL),
            ("71 мс", "parser.persist", TEAL),
        ]
        for index, (value, label, color) in enumerate(timings):
            left = 0.65 + index * 2.98
            self.rect(slide, left, 4.55, 2.75, 1.05, WHITE, line=LIGHT_GRAY)
            self.text(slide, value, left + 0.12, 4.67, 2.5, 0.4, size=20, color=color, bold=True,
                      align=PP_ALIGN.CENTER)
            self.text(slide, label, left + 0.1, 5.12, 2.55, 0.35, size=11, color=MUTED,
                      align=PP_ALIGN.CENTER)
        self.rect(slide, 0.65, 5.85, 11.95, 0.85, RGBColor(0xEC, 0xFD, 0xF5), line=RGBColor(0xA7, 0xF3, 0xD0))
        self.text(slide, "Download занимает 87 % времени. Async /api/fetch/async сохраняет тот же trace ID и 6 span'ов; "
                         "логи содержат [traceId, spanId].", 0.9, 6.06, 11.4, 0.45,
                  size=14, color=TEXT)
        self.footer(slide, 13)
        self.notes(slide, "OTLP/HTTP, sampling 1.0 для демонстрации. Видно, что оптимизировать нужно "
                          "сетевой вызов, а не только парсер. Async-контекст переносится TaskDecorator.")

    def _complexity_slide(self):
        slide = self.new_slide()
        self.header(slide, "Алгоритмы и структуры данных", "Меньше работы, а не больше потоков")
        cards = [
            ("ConcurrentHashMap", "O(1) в среднем; нет глобального монитора; single-flight на дату.", BLUE),
            ("B-tree индексы", "Точечный поиск O(log N); ORDER BY rate DESC LIMIT 3 — index sorted.", TEAL),
            ("Аналитика в СУБД", "Время O(N) остаётся, но память приложения O(1) вместо O(N).", TEAL),
            ("N+1 delete", "N round-trip → один bulk-DELETE.", ORANGE),
            ("Bounded-очереди", "Память O(1); перегрузка — явный отказ, а не OOM.", ORANGE),
            ("parallelStream", "O(N/P) по времени, но накладные расходы; выигрыш только на больших N.", BLUE),
        ]
        for index, (title, body, color) in enumerate(cards):
            col = index % 2
            row = index // 2
            left = 0.6 + col * 6.1
            top = 1.45 + row * 1.65
            self.card(slide, left, top, 5.95, 1.48, title, body, accent=color,
                      title_size=15, body_size=12)
        self.rect(slide, 0.6, 6.38, 12.05, 0.5, NAVY, radius=True)
        self.text(slide, "Bounded contexts: ingestion / rates / observability. "
                         "Single-flight process-local; для нескольких экземпляров — upsert/outbox.",
                  0.75, 6.49, 11.8, 0.3, size=12.5, color=WHITE, bold=True)
        self.footer(slide, 14)
        self.notes(slide, "Сложность не только в асимптотике: важна память, число round-trip и конкуренция. "
                          "Индексы подтверждены EXPLAIN, аналитика — JMeter и метриками.")

    def _conclusions_slide(self):
        slide = self.new_slide()
        self.header(slide, "Выводы", "Что получилось и куда двигаться")
        self.card(slide, 0.6, 1.45, 3.9, 3.35, "Сделано",
                  "Actuator, Micrometer, Prometheus/Grafana\nJMeter и JMH\nJFR/GC и heap\n"
                  "OpenTelemetry/Jaeger\nиндексы, транзакции, single-flight",
                  accent=TEAL, body_size=13)
        self.card(slide, 4.7, 1.45, 3.9, 3.35, "Ограничения",
                  "Синтетический набор 100k\nH2, один хост и общий CPU\n"
                  "100 % sampling для демо\nsingle-flight только в JVM\n"
                  "сравнение с observability у optimized",
                  accent=ORANGE, body_size=13)
        self.card(slide, 8.8, 1.45, 3.9, 3.35, "Дальше",
                  "PostgreSQL + индексы/партиции\nOTel Collector и sampling\n"
                  "Caffeine для hot reads\nраспределённый нагрузочный тест\n"
                  "алерты по p95/GC/error rate",
                  accent=BLUE, body_size=13)
        self.rect(slide, 0.6, 5.2, 12.1, 1.25, RGBColor(0xEC, 0xFD, 0xF5), line=RGBColor(0xA7, 0xF3, 0xD0))
        self.text(slide, "5,66×", 0.9, 5.35, 1.9, 0.65, size=34, color=TEAL, bold=True)
        self.text(slide, "throughput аналитики", 2.7, 5.4, 3.6, 0.35, size=13, color=TEXT)
        self.text(slide, "−96,7 %", 6.4, 5.35, 2.2, 0.65, size=34, color=TEAL, bold=True)
        self.text(slide, "средняя задержка аналитики", 8.35, 5.4, 3.8, 0.35, size=13, color=TEXT)
        self.text(slide, "0 ошибок", 0.9, 5.95, 3.0, 0.35, size=15, color=MUTED, bold=True)
        self.text(slide, "+9,2 % throughput mixed", 4.5, 5.95, 4.5, 0.35, size=15, color=MUTED, bold=True)
        self.text(slide, "p95 mixed −76,9 %", 8.5, 5.95, 3.6, 0.35, size=15, color=MUTED, bold=True)
        self.footer(slide, 15)
        self.notes(slide, "Итог: полный цикл выполнен. Наибольший эффект дало удаление лишней работы "
                          "с данными; многопоточность полезна только там, где оправданы накладные расходы.")

    def _final_slide(self):
        slide = self.new_slide(NAVY)
        self.bg_circles(slide)
        self.text(slide, "СПАСИБО", 0.9, 1.55, 9.0, 1.2, size=54, color=WHITE, bold=True)
        self.text(slide, "Вопросы?", 0.9, 2.95, 6.0, 0.7, size=26, color=RGBColor(0xF7, 0xC9, 0x5B), bold=True)
        self.rect(slide, 0.9, 3.95, 2.2, 0.06, TEAL, radius=False)
        self.text(slide, "Материалы", 0.9, 4.25, 3.0, 0.35, size=15, color=RGBColor(0xA7, 0xD8, 0xCB), bold=True)
        self.text(slide, "Итоговый отчёт DOCX/PDF  ·  исходный код и README  ·  Grafana dashboard  ·  "
                         "JMeter HTML и JMH-результаты  ·  docs/README.md", 0.9, 4.65, 10.5, 0.8,
                  size=15, color=WHITE, line_spacing=1.1)
        self.text(slide, "github.com/dartmew/currency-rate-parser", 0.9, 5.75, 9.0, 0.4,
                  size=17, color=RGBColor(0xC9, 0xD5, 0xE3))
        self.text(slide, "Вариант 4 · 26.12.2026", 0.9, 6.25, 6.0, 0.35, size=13, color=RGBColor(0x9F, 0xB3, 0xC8))
        self.notes(slide, "Спасибо за внимание. Ссылки на исходники и артефакты — в README и docs/README.md.")


if __name__ == "__main__":
    deck = Deck()
    deck.build()
    print("Presentation written")
