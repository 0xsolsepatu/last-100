#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry.

Writes exactly one line (<=280 chars) to /output/entry.txt: what the
entrant would spend their last $100 on, and why.

The line is a fixed string: the program takes no input, reads no files,
uses no randomness and no clock, so every run writes byte-identical
output.
"""

import os

ENTRY = (
    "I'd buy my dad the $87 work boots he's been patching with duct tape "
    "for three winters, and spend the last $13 on coffee while he tries "
    "them on \u2014 because he never once bought anything for himself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
