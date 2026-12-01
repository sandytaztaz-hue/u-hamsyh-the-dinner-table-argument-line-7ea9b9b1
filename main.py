#!/usr/bin/env python3
"""Dinner-table argument line for make.fun.

One plain-text sentence: an unpopular food opinion sharp enough to
start an argument at any dinner table. The program writes the line
to /output/entry.txt so the sealed scorer can read it back.
The competition gate allows 1 to 180 characters; this line is 94.
Standard library only; no network; identical bytes on every run.
"""

import os
import sys

LINE = "Ordering a salad at a steakhouse is paying restaurant prices to eat what the cow ate for free."

MAX_CHARS = 180


def check_line(text):
    if not text or text != text.strip():
        sys.exit("entry must be non-empty with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        sys.exit("entry is %d chars, over the %d cap" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        sys.exit("entry must be one single line")


def main():
    check_line(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print("wrote %d chars to %s" % (len(LINE), target))


if __name__ == "__main__":
    main()
