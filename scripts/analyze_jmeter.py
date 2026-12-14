#!/usr/bin/env python3
"""Считает сводные метрики JMeter по JTL-файлам.

Использование:
    python scripts/analyze_jmeter.py loadtest/results
Результат:
    loadtest/results/jmeter-summary.csv
    loadtest/results/jmeter-summary.json
"""
from __future__ import annotations

import csv
import json
import math
import sys
from collections import defaultdict
from pathlib import Path


def percentile(sorted_values: list[int], p: float) -> float:
    """Перцентиль по формуле JMeter (Statistics.getPercentile)."""
    if not sorted_values:
        return 0.0
    if len(sorted_values) == 1:
        return float(sorted_values[0])
    count = len(sorted_values)
    position = (p / 100.0) * (count + 1)
    if position < 1:
        return float(sorted_values[0])
    if position >= count:
        return float(sorted_values[-1])
    lower_index = int(math.floor(position)) - 1
    lower = sorted_values[lower_index]
    upper = sorted_values[lower_index + 1]
    fraction = position - math.floor(position)
    return lower + (upper - lower) * fraction


def analyze_file(jtl: Path) -> dict:
    rows = []
    with jtl.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            if not row.get("elapsed"):
                continue
            row["elapsed"] = int(float(row["elapsed"]))
            row["timeStamp"] = int(float(row["timeStamp"]))
            rows.append(row)

    if not rows:
        return {}

    start_ms = min(row["timeStamp"] for row in rows)
    end_ms = max(row["timeStamp"] + row["elapsed"] for row in rows)
    duration_s = max((end_ms - start_ms) / 1000.0, 0.001)

    def stats(items: list[dict]) -> dict:
        elapsed = sorted(row["elapsed"] for row in items)
        failures = sum(1 for row in items if str(row.get("success", "")).lower() != "true")
        label_start = min(row["timeStamp"] for row in items)
        label_end = max(row["timeStamp"] + row["elapsed"] for row in items)
        label_duration_s = max((label_end - label_start) / 1000.0, 0.001)
        return {
            "samples": len(items),
            "failures": failures,
            "avg_ms": sum(elapsed) / len(elapsed),
            "min_ms": elapsed[0],
            "p50_ms": percentile(elapsed, 50.0),
            "p90_ms": percentile(elapsed, 90.0),
            "p95_ms": percentile(elapsed, 95.0),
            "p99_ms": percentile(elapsed, 99.0),
            "max_ms": elapsed[-1],
            "throughput_rps": len(items) / label_duration_s,
        }

    grouped: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        grouped[row["label"]].append(row)

    result = {
        "file": str(jtl),
        "duration_s": duration_s,
        "overall": stats(rows),
        "labels": {label: stats(items) for label, items in sorted(grouped.items())},
    }
    return result


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    results_dir = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root / "loadtest" / "results"
    analyses = []
    for jtl in sorted(results_dir.rglob("result.jtl")):
        analysis = analyze_file(jtl)
        if analysis:
            analysis["run"] = jtl.relative_to(results_dir).parts[0]
            analyses.append(analysis)

    summary = []
    for analysis in analyses:
        for scope, data in [("overall", analysis["overall"]), *analysis["labels"].items()]:
            summary.append({"run": analysis["run"], "label": scope, **data})

    csv_path = results_dir / "jmeter-summary.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        fields = ["run", "label", "samples", "failures", "avg_ms", "min_ms", "p50_ms",
                  "p90_ms", "p95_ms", "p99_ms", "max_ms", "throughput_rps"]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in summary:
            writer.writerow({field: row[field] for field in fields})

    json_path = results_dir / "jmeter-summary.json"
    json_path.write_text(json.dumps(analyses, ensure_ascii=False, indent=2), encoding="utf-8")
    for row in summary:
        print(
            f"{row['run']:28s} {row['label']:34s} "
            f"n={row['samples']:4d} avg={row['avg_ms']:8.2f}ms "
            f"p95={row['p95_ms']:8.2f}ms p99={row['p99_ms']:8.2f}ms "
            f"rps={row['throughput_rps']:8.1f} err={row['failures']}"
        )
    print(f"\nCSV: {csv_path}\nJSON: {json_path}")


if __name__ == "__main__":
    main()
