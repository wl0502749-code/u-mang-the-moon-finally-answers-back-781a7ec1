#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

Writes one line, in the Moon's voice, answering the wishes, howls and
late-night promises of everyone staring up at it, to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters, not
only white space. The line below is 152 characters.
"""

import os

ENTRY = (
    "Every night you wish on me, howl at me, and promise you'll change "
    "at 2 a.m. \u2014 four billion years of it, and not one of you has "
    "wished me goodnight back."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
