#!/usr/bin/env python3
"""make.fun bounty entry: "Apakah semua air sama?"

Writes one funny one-line answer to /output/entry.txt.
Deterministic: no input, no network, no randomness, no clock.
"""

import os

LINE = "Tidak \u2014 air hujan gratis, air laut asin, air mataku mahal: sama-sama H\u2082O, bedanya cuma nasib dan tagihan."

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
