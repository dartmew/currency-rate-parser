#!/usr/bin/env python3
"""Строит графики для отчёта по JMH, JMeter и GC-логу."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

CHARTS = ROOT / "docs" / "charts"
CHARTS.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 12,
    "axes.labelsize": 10,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "grid.linestyle": "--",
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "axes.spines.top": False,
    "axes.spines.right": False,
})

BASELINE = "#8B95A7"
OPTIMIZED = "#178F72"
FOR_COLOR = "#3B82F6"
STREAM_COLOR = "#F59E0B"
PARALLEL_COLOR = "#10B981"


def bar_labels(ax, bars, fmt="{:,.1f}"):
    for bar in bars:
        height = bar.get_height()
        ax.annotate(
            fmt.format(height),
            (bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 3),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=8,
        )


def jmh_charts():
    data = json.loads((ROOT / "docs" / "evidence" / "jmh-result.json").read_text(encoding="utf-8"))
    by_key = {}
    for item in data:
        method = item["benchmark"].rsplit(".", 1)[-1]
        valutes = int(item["params"]["valutes"])
        by_key[(method, valutes)] = {
            "score": item["primaryMetric"]["score"],
            "error": item["primaryMetric"].get("scoreError", 0.0) or 0.0,
            "alloc": item["secondaryMetrics"]["gc.alloc.rate.norm"]["score"],
        }

    methods = [("parseForLoop", "for"), ("parseStream", "Stream"), ("parseParallelStream", "parallelStream")]
    colors = [FOR_COLOR, STREAM_COLOR, PARALLEL_COLOR]

    for metric, ylabel, title, scale, suffix, output in [
        ("score", "Среднее время, мкс/операция", "JMH: время разбора XML", 1.0, " мкс", "jmh-latency.png"),
        ("alloc", "Аллокации, МБ/операция", "JMH: аллокации при разборе XML", 1 / 1_048_576, " МБ", "jmh-allocation.png"),
    ]:
        fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
        for ax, valutes in zip(axes, (50, 1000)):
            values = [by_key[(method, valutes)][metric] * scale for method, _ in methods]
            errors = [
                by_key[(method, valutes)]["error"] * scale if metric == "score" else 0.0
                for method, _ in methods
            ] if metric == "score" else None
            labels = [label for _, label in methods]
            bars = ax.bar(labels, values, color=colors, yerr=errors, capsize=4)
            bar_labels(ax, bars, "{:,.2f}" if metric == "alloc" else "{:,.1f}")
            ax.set_title(f"{valutes} валют" + (" (профиль ЦБ)" if valutes == 50 else " (нагрузочный профиль)"))
            ax.set_ylabel(ylabel)
            ax.set_ylim(0, max(values) * 1.28 if max(values) else 1)
        fig.suptitle(title, fontsize=14)
        fig.tight_layout()
        fig.savefig(CHARTS / output, dpi=180, bbox_inches="tight")
        plt.close(fig)


def jmeter_charts():
    summary = json.loads((ROOT / "loadtest" / "results" / "jmeter-summary.json").read_text(encoding="utf-8"))
    runs = {run["run"]: run for run in summary}

    def label(run, name):
        return runs[run]["labels"][name]

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
    mixed = axes[0]
    names = ["GET /api/answer", "GET /api/rate"]
    categories = ["/api/answer", "/api/rate"]
    series = [
        ("baseline avg", "baseline-mixed", "avg_ms", BASELINE, None),
        ("optimized avg", "optimized-mixed", "avg_ms", OPTIMIZED, None),
        ("baseline p95", "baseline-mixed", "p95_ms", BASELINE, "//"),
        ("optimized p95", "optimized-mixed", "p95_ms", OPTIMIZED, "//"),
    ]
    width = 0.2
    import numpy as np

    x = np.arange(len(categories))
    for index, (legend, run, metric, color, hatch) in enumerate(series):
        values = [label(run, name)[metric] for name in names]
        bars = mixed.bar(x + (index - 1.5) * width, values, width, label=legend,
                         color=color, hatch=hatch, alpha=1.0 if "optimized" in legend else 0.65)
        bar_labels(mixed, bars, "{:.1f}")
    mixed.set_xticks(x, categories)
    mixed.set_ylabel("мс")
    mixed.set_title("Смешанная нагрузка (60 потоков)")
    mixed.legend(ncol=2, fontsize=8)

    analytics = axes[1]
    labels = ["avg", "p95"]
    baseline = [label("baseline-analytics", "GET /api/analytics")[f"{m}_ms"] for m in labels]
    optimized = [label("optimized-analytics", "GET /api/analytics")[f"{m}_ms"] for m in labels]
    x = np.arange(len(labels))
    bars = analytics.bar(x - width / 2, baseline, width, label="baseline", color=BASELINE, alpha=0.65)
    bar_labels(analytics, bars, "{:.1f}")
    bars = analytics.bar(x + width / 2, optimized, width, label="optimized", color=OPTIMIZED)
    bar_labels(analytics, bars, "{:.1f}")
    analytics.set_xticks(x, ["average", "p95"])
    analytics.set_ylabel("мс")
    analytics.set_title("Аналитика: 100k строк, 10 потоков")
    analytics.legend(fontsize=8)
    fig.suptitle("JMeter: задержка до и после оптимизаций", fontsize=14)
    fig.tight_layout()
    fig.savefig(CHARTS / "jmeter-latency.png", dpi=180, bbox_inches="tight")
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.2))
    for ax, title, run_b, run_o in [
        (axes[0], "Смешанная нагрузка", "baseline-mixed", "optimized-mixed"),
        (axes[1], "Аналитика", "baseline-analytics", "optimized-analytics"),
    ]:
        values = [runs[run_b]["overall"]["throughput_rps"], runs[run_o]["overall"]["throughput_rps"]]
        bars = ax.bar(["baseline", "optimized"], values, color=[BASELINE, OPTIMIZED], alpha=1.0)
        bar_labels(ax, bars, "{:,.1f}")
        ax.set_ylabel("запросов/с")
        ax.set_title(title)
        ax.set_ylim(0, max(values) * 1.25)
    fig.suptitle("JMeter: пропускная способность", fontsize=14)
    fig.tight_layout()
    fig.savefig(CHARTS / "jmeter-throughput.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def gc_chart():
    log_path = ROOT / "docs" / "evidence" / "optimized-gc.log"
    pattern = re.compile(
        r"\[[^\]]+\]\[(?P<uptime>[\d.]+)s\].*?GC\((?P<id>\d+)\) "
        r"Pause (?P<kind>.*?) (?P<heap>[\d]+M->[\d]+M\([\d]+M\)) (?P<pause>[\d.]+)ms"
    )
    events = []
    for line in log_path.read_text(encoding="utf-8", errors="replace").splitlines():
        match = pattern.search(line)
        if match and "[gc,start" not in line:
            heap_after = int(re.search(r"->(\d+)M", match.group("heap")).group(1))
            events.append({
                "uptime": float(match.group("uptime")),
                "id": int(match.group("id")),
                "kind": match.group("kind"),
                "pause": float(match.group("pause")),
                "heap_after": heap_after,
            })

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.3))
    young = [e for e in events if "Young" in e["kind"]]
    other = [e for e in events if "Young" not in e["kind"]]
    axes[0].bar([e["uptime"] for e in young], [e["pause"] for e in young],
                width=0.8, color=OPTIMIZED, label="Young GC")
    if other:
        axes[0].bar([e["uptime"] for e in other], [e["pause"] for e in other],
                    width=0.8, color=STREAM_COLOR, label="Remark / Cleanup")
    axes[0].set_xlabel("Uptime, с")
    axes[0].set_ylabel("Пауза, мс")
    axes[0].set_title("Паузы G1 GC")
    axes[0].axvspan(21.0, 30.0, color="#E5E7EB", alpha=0.45, label="нагрузка + fetch")
    axes[0].legend(fontsize=8)
    axes[0].set_xlim(left=0)

    axes[1].plot([e["uptime"] for e in events], [e["heap_after"] for e in events],
                 color=OPTIMIZED, marker="o", linewidth=1.8, markersize=4)
    axes[1].set_xlabel("Uptime, с")
    axes[1].set_ylabel("Heap после GC, МБ")
    axes[1].set_title("Heap после сборки мусора")
    axes[1].set_ylim(bottom=0)
    fig.suptitle("GC-лог optimized-приложения (G1, Xms512m, Xmx2g)", fontsize=14)
    fig.tight_layout()
    fig.savefig(CHARTS / "gc-pauses.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    jmh_charts()
    jmeter_charts()
    gc_chart()
    print("charts written to", CHARTS)
