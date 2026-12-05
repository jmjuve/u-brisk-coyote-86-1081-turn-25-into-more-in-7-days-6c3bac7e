#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes the single-line entry to entry.txt in $MAKEFUN_OUTPUT_DIR
(default ./out). Deterministic, offline, fast.
"""
import os
import sys

ENTRY = (
    "Split $25 into five $5 lots: buy clearance phone cases at a thrift "
    "store today, list each for $15 tonight on a resale app, and roll "
    "every sale into more stock \u2014 if one doesn't sell in 48 hours, "
    "cut it to $10; aim for $150 by day seven."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.replace(tmp, path)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    if back != ENTRY + "\n":
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
