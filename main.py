#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one fixed out-of-office one-liner to /output/entry.txt.
Deterministic: the same line on every run. Stdlib only, no network.
"""

import os

ENTRY = "I'm away until Monday. My cat has claimed my keyboard as a bed, and I don't argue with her anymore."


def main():
    entry = ENTRY.strip()
    if not 1 <= len(entry) <= 120 or "\n" in entry:
        raise SystemExit("entry must be one line of 1-120 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
