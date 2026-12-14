#!/usr/bin/env python3
"""Схема компонентов и границ ответственности."""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "charts" / "architecture.png"
OUT.parent.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"

fig, ax = plt.subplots(figsize=(12, 6.4))
ax.set_xlim(0, 120)
ax.set_ylim(0, 68)
ax.axis("off")

BLUE = "#DBEAFE"
BLUE_EDGE = "#60A5FA"
GREEN = "#D1FAE5"
GREEN_EDGE = "#34D399"
ORANGE = "#FEF3C7"
ORANGE_EDGE = "#F59E0B"
GRAY_EDGE = "#9CA3AF"


def region(x, y, w, h, title, color, edge):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5,rounding_size=1.2",
                                facecolor=color, edgecolor=edge, linewidth=1.2, linestyle="--"))
    ax.text(x + w / 2, y + h - 2, title, ha="center", va="top", fontsize=11, weight="bold", color="#111827")


def box(x, y, w, h, text, facecolor="white", edgecolor=GRAY_EDGE, fontsize=9):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.35,rounding_size=0.7",
                                facecolor=facecolor, edgecolor=edgecolor, linewidth=1.0))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color="#111827")


def arrow(a, b):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=12, linewidth=1.2,
                                 color="#374151", shrinkA=2, shrinkB=2, connectionstyle="arc3,rad=0.0"))


region(2, 8, 36, 48, "Ingestion", BLUE, BLUE_EDGE)
region(42, 8, 38, 48, "Rates / Storage", GREEN, GREEN_EDGE)
region(84, 8, 34, 48, "Observability", ORANGE, ORANGE_EDGE)

box(5, 44, 30, 8, "CurrencyController\n/api/fetch, /api/answer", "#EFF6FF", BLUE_EDGE)
box(5, 32, 30, 9, "CurrencyParsingService\nsingle-flight ConcurrentHashMap\nObservation + метрики", "#EFF6FF", BLUE_EDGE)
box(5, 18, 30, 10, "CbrRateSource → CurrencyXmlParser\nWebClient timeout 15 с\nFOR_LOOP / STREAM / PARALLEL_STREAM", "#EFF6FF", BLUE_EDGE)

box(45, 44, 32, 8, "RatePersistenceService\n@Transactional(deleteByDate + saveAll)", "#ECFDF5", GREEN_EDGE)
box(45, 32, 32, 9, "CurrencyRateRepository\naggregate projections\ncount/sum/avg/top-3", "#ECFDF5", GREEN_EDGE)
box(45, 20, 32, 8, "H2 currency_rates\nUNIQUE(code,date), idx(date), idx(rate)", "#ECFDF5", GREEN_EDGE)
box(48, 9, 26, 6, "CurrencyAnalyticsService", "#ECFDF5", GREEN_EDGE, 8)

box(87, 44, 28, 8, "Micrometer / Actuator\nParserMetrics", "#FFFBEB", ORANGE_EDGE)
box(87, 33, 28, 7, "Prometheus → Grafana\nthroughput / p95 / GC", "#FFFBEB", ORANGE_EDGE)
box(87, 22, 28, 7, "OpenTelemetry → Jaeger\nparser.fetch/download/parse/persist", "#FFFBEB", ORANGE_EDGE)
box(87, 11, 28, 7, "SLF4J / Logback AsyncAppender\nMDC traceId / spanId", "#FFFBEB", ORANGE_EDGE)

arrow((20, 44), (20, 41))
arrow((20, 32), (20, 28))
arrow((35, 36.5), (45, 48))
arrow((61, 44), (61, 41))
arrow((61, 32), (61, 28))
arrow((61, 16), (61, 20))

ax.text(60, 64.8, "Currency Rate Parser: компоненты и границы ответственности",
        ha="center", va="center", fontsize=15, weight="bold")
ax.text(60, 61.6,
        "Модульный монолит: ingestion не знает про HTTP API и Actuator; rates отвечает за транзакции и БД; observability подключена через Micrometer/Observation.",
        ha="center", va="center", fontsize=8.5, color="#4B5563")
ax.text(60, 4.6,
        "Внешние потоки: CBR XML → CbrRateSource/CurrencyXmlParser; JMeter → HTTP API. Сплошные стрелки показывают основные вызовы/потоки данных.",
        ha="center", va="center", fontsize=8.5, color="#4B5563")

fig.tight_layout()
fig.savefig(OUT, dpi=180, bbox_inches="tight")
plt.close(fig)
print(OUT)
