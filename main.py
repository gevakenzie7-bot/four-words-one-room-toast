#!/usr/bin/env python3
"""Four Words, One Room — entry program.

Writes one line of direct speech to /output/entry.txt (or $ENTRY_OUTPUT).
Python 3.13, standard library only, no network.
"""

import os
import sys

ENTRY = "I stood up for the toast and said, 'The groom's my ex. I mean, congratulations.'"


def main() -> int:
    # Gate: the entry must be UTF-8 text of 1 to 140 characters,
    # a single line, and not only whitespace.
    text = ENTRY
    if not (1 <= len(text) <= 140):
        print(f"entry is {len(text)} characters, must be 1-140", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
