#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one fixed out-of-office one-liner to /output/entry.txt.
Deterministic: the same line on every run. Stdlib only, no network.
"""

import os

ENTRY = "I'm away until Monday, teaching my cat that my keyboard is not a bed."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
