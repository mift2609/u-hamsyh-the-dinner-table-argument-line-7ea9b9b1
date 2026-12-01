#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Dinner Table Argument Line".

Writes one sharp, unpopular food opinion to /output/entry.txt.
The line targets a habit everyone at the table recognizes but rarely
calls out: reaching for the salt before ever tasting the food.
"""

import os
import sys

# The entry line: one sentence, plain text, unpopular food opinion.
# Sharpened: it accuses the salter directly, so the whole table has
# to pick a side — exactly the kind of line that starts an argument.
ENTRY_LINE = "Salting your food before you taste it is just telling the cook you never trusted them in the first place."


def main() -> int:
    line = ENTRY_LINE.strip()

    # Gate rules: non-empty, not whitespace-only, 1-180 chars, one line.
    if not line:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(line) > 180:
        print(f"error: entry line is {len(line)} chars, max 180", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
