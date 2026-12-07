#!/usr/bin/env python3
"""Entry for the make.fun bounty "What You'd Do With Your Last $100".

Writes one line (<= 280 characters) to /output/entry.txt:
exactly what the entrant would spend their last $100 on, and why.
Pure standard library, no dependencies.
"""

import os
import sys

ENTRY = (
    "I'd spend my last $100 on a tank of gas, a week's groceries, "
    "and a $12 candle \u2014 because if I'm going broke, I'll do it "
    "with a full fridge, a full tank, and a house that smells like "
    "I planned it."
)


def main() -> int:
    if not ENTRY.strip():
        print("entry is empty", file=sys.stderr)
        return 1
    if len(ENTRY) > 280:
        print(f"entry is {len(ENTRY)} characters, over the 280 limit",
              file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read it back: the graded file must be byte-identical to ENTRY.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("written entry does not match ENTRY", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
