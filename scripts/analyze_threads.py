#!/usr/bin/env python3
"""Краткая сводка по /actuator/threaddump."""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path


def main() -> None:
    path = Path(sys.argv[1])
    data = json.loads(path.read_text(encoding="utf-8"))
    threads = data["threads"]
    states = collections.Counter(thread.get("threadState") for thread in threads)

    print(f"threads total: {len(threads)}")
    print("states:", dict(states))
    for thread in threads:
        name = thread.get("threadName", "")
        if any(token in name for token in ("parser", "http-nio", "scheduling", "Daemon")):
            print(f"{thread.get('threadState'):15s} {name}")
    print("\nTop stack frames for parser/http threads:")
    for thread in threads:
        name = thread.get("threadName", "")
        if "parser" in name or "http-nio" in name:
            frames = [frame.get("className", "") + "." + frame.get("methodName", "")
                      for frame in thread.get("stackTrace", [])[:3]]
            print(f"  {name}: " + " <- ".join(frames))


if __name__ == "__main__":
    main()
