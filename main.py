#!/usr/bin/env python3
"""The Office One-Liner Open: one joke about office life.

Writes a single short joke about office life to /output/entry.txt.
Stdlib only, deterministic, no network, no input, no randomness.
"""

import os
import sys

ENTRY = (
    "Management installed software to catch who's slacking off. "
    "Yesterday it flagged itself \u2014 six months running in the "
    "background, zero work done, just like the rest of us."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not text:
        sys.exit("error: entry text is empty")
    if "\n" in text or "\r" in text:
        sys.exit("error: entry must be a single line")
    if text[-1] not in ".!?":
        sys.exit("error: entry must end with terminal punctuation")
    if "  " in text:
        sys.exit("error: entry has double spaces")
    if len(text) > MAX_CHARS:
        sys.exit(
            f"error: entry is {len(text)} characters, "
            f"over the {MAX_CHARS} character limit"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
