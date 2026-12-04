#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Reads the one line a coding agent sends its human after burning the
whole month's API budget overnight, writes it verbatim to
/output/entry.txt (or $OUTPUT_DIR/entry.txt), and prints it verbatim.
"""
import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        text = f.read()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
