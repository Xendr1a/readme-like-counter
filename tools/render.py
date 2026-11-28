#!/usr/bin/env python3
"""Local ASCII rendering of count.txt. Deliberately not used by CI."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
n = int((ROOT / "count.txt").read_text().strip() or 0)

filled = min(8, n * 8 // 100)
print(f"♥ {n}")
print(f"[{'█' * filled}{'░' * (8 - filled)}] {n} / 100")

if n >= 1000:
    print("🚀 1000 达成")
elif n >= 100:
    print("🎉 100 达成")
