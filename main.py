#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one original out-of-office line to /output/entry.txt.
Standard library only; fully deterministic — the same line on every run.
"""

import os

LINE = "Out until Thursday \u2014 somewhere with no signal and very good soup. I'll answer when I'm back, probably sunburned."


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 120:
        raise SystemExit(f"line is {len(text)} chars, must be 1-120")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
