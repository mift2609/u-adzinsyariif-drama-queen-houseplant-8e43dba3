#!/usr/bin/env python3
"""Drama Queen Houseplant — one-line entry.

Writes a single dramatic, funny line in the voice of an unwatered
houseplant to /output/entry.txt (or $OUTPUT_PATH when set, for local
testing). Deterministic, no network, no dependencies.
"""

import os
import sys

LINE = (
    "Day 43 without water: I have stopped photosynthesizing out of spite "
    "and named the cactus my next of kin."
)


def main() -> int:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(output_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
