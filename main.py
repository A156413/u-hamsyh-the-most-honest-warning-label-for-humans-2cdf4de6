#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans -- make.fun entry.

Writes a single honest warning label for humans to /output/entry.txt.
Pure Python 3 standard library. Deterministic: no network, no randomness,
no clock -- every run writes exactly the same line.
"""

import os

ENTRY_TEXT = (
    "WARNING: This human runs on 4 hours of sleep, 3 cups of coffee, "
    "and sheer denial \u2014 do not operate heavy machinery, "
    "relationships, or group chats before noon."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
