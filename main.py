"""Turn $25 into more in 7 days: one line.

Builds the entry line from clearly-named parts, guards the
1-240 character one-line gate, and writes it to entry.txt.
"""

import os

# --- Entry parts (joined with single spaces) ------------------------------
ACTION = "Split $25 into five $5 lots:"
SOURCE = "buy clearance phone cases at a thrift store today,"
LISTING = "list each for $15 tonight on a resale app,"
COMPOUND = "and roll every sale into more stock \u2014"
FALLBACK = "if one doesn't sell in 48 hours, cut it to $10;"
TARGET = "aim for $150 by day seven."

PARTS = [ACTION, SOURCE, LISTING, COMPOUND, FALLBACK, TARGET]

MIN_LEN = 1
MAX_LEN = 240


def build_entry() -> str:
    """Assemble the single-line entry from its named parts."""
    line = " ".join(PARTS)
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(not part.strip() for part in PARTS):
        raise ValueError("entry part must not be empty")
    if "  " in line or line != line.strip():
        raise ValueError("entry must not contain double spaces or padding")
    if not MIN_LEN <= len(line) <= MAX_LEN:
        raise ValueError(
            f"entry length {len(line)} outside {MIN_LEN}-{MAX_LEN} gate"
        )
    return line


def main() -> None:
    entry = build_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
