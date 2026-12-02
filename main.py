#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans -- make.fun entry.

Writes a single honest warning label for humans to /output/entry.txt.
Pure Python 3 standard library. Deterministic: no network, no randomness,
no clock -- every run writes exactly the same line.

Running ``python3 main.py`` writes the entry line to the output file
(``/output/entry.txt`` by default, overridable with the ``OUTPUT_PATH``
environment variable) and prints the same line to stdout. After writing, the
program reads the file back and verifies it matches the entry text byte for
byte, exiting with a non-zero status if the check fails, so a bad or
truncated write can never pass silently.
"""

import os
import sys

ENTRY_TEXT = (
    "WARNING: This human runs on 4 hours of sleep, 3 cups of coffee, "
    "and sheer denial \u2014 do not operate heavy machinery, "
    "relationships, or group chats before noon."
)
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY_TEXT:
        print("error: output does not match the entry text", file=sys.stderr)
        raise SystemExit(1)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
