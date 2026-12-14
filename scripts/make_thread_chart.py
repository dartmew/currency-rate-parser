#!/usr/bin/env python3
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "charts" / "thread-states.png"

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})
states = ["RUNNABLE", "TIMED_WAITING", "WAITING", "BLOCKED"]
values = [27, 33, 8, 0]
colors = ["#178F72", "#3B82F6", "#F59E0B", "#9CA3AF"]
fig, ax = plt.subplots(figsize=(7.2, 4.2))
bars = ax.barh(states[::-1], values[::-1], color=colors[::-1])
for bar, value in zip(bars, values[::-1]):
    ax.text(value + 0.6, bar.get_y() + bar.get_height() / 2, str(value), va="center", fontsize=11)
ax.set_xlabel("Потоков")
ax.set_title("Thread dump: 68 потоков, BLOCKED = 0")
ax.set_xlim(0, 38)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(OUT, dpi=180, bbox_inches="tight")
print(OUT)
