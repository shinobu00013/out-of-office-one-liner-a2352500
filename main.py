#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one original out-of-office line to /output/entry.txt.
Standard library only; fully deterministic — the same line on every run.
"""

import os
import sys

LINE = "Out until Thursday \u2014 somewhere with no signal and very good soup. I'll answer when I'm back, probably sunburned."
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= 120:
        print(f"line is {len(text)} chars, must be 1-120", file=sys.stderr)
        return 2
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
