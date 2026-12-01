#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line - entry 1.

Writes the one-line ice pitch to /output/entry.txt.

The gate requires UTF-8 text of 1 to 199 characters, not only
whitespace; this line is 124 characters, so it passes with room to
spare. The output directory is created if the sandbox has not made
it yet, and the length is checked before writing so a bad edit can
never silently produce an invalid entry.
"""

import os

LINE = "Your glacier is melting, friend — buy my ice now and you'll own the only private rink left when the neighbours are paddling."

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= 199:
        raise SystemExit(f"line is {len(LINE)} characters, must be 1-199")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
