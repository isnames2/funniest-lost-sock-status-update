"""Funniest Lost Sock Status Update — make.fun entry.

Writes one status update, in the voice of a lost sock that has ended
up behind the fridge, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure Python standard library; deterministic output.
"""

import os
from pathlib import Path

ENTRY = "Day 9 behind the fridge. Dust is my only friend. If the vacuum asks, I was never here."
# 86 characters — inside the 1–120 gate.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
