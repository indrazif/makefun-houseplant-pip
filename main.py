#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You: the one-line performance review
a houseplant writes about its caretaker, in the plant's own voice — honest
about the watering, the light and the neglect.

Writes the line (1..199 characters, one line) to /output/entry.txt.
MAKEFUN_OUTPUT_DIR or OUTDIR overrides the folder for local runs.
"""
import os
import sys
from pathlib import Path

LIMIT = 199
LINE = (
    "Gary watered me with flat cola eleven times, kept me in a windowless "
    "bathroom for a month, and wonders why I gossip. I am Bartholomew the "
    "fern. The cactus has already hired a lawyer."
)


def main() -> None:
    if not LINE.strip() or len(LINE) > LIMIT or "\n" in LINE:
        sys.exit(f"line must be one line of 1..{LIMIT} characters, got {len(LINE)}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
