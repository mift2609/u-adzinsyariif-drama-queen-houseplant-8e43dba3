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

# Competition gate: the entry line must be 1–140 characters.
if not 1 <= len(LINE) <= 140:
    raise SystemExit(
        f"entry line must be 1-140 characters, got {len(LINE)}"
    )


def main() -> int:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(output_path)
    try:
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
        with open(output_path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"error: cannot write output to {output_path}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
