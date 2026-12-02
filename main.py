#!/usr/bin/env python3
"""make.fun bounty entry: "Apakah semua air sama?"

Writes one funny one-line answer to /output/entry.txt.
Deterministic: no input, no network, no randomness, no clock.
"""

import os

LINE = "Tidak \u2014 air hujan gratis, air laut asin, air mataku mahal: sama-sama H\u2082O, bedanya cuma nasib dan tagihan."

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
ENTRY_FILENAME = "entry.txt"


def entry_path():
    """Full path of the output file, derived from the output directory."""
    return os.path.join(OUTPUT_DIR, ENTRY_FILENAME)


def write_entry(path):
    """Write the answer line to path, creating the parent dir if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


def main():
    write_entry(entry_path())


if __name__ == "__main__":
    main()
