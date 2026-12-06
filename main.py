#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line naming gold as the better store of value a year
out, with the reason, to /output/entry.txt and to stdout.
"""

import os

# One line only: the judge counts every character, so nothing here is spare.
ENTRY = "Gold: it pays no yield, but Bitcoin's price is set by leveraged longs being liquidated \u2014 value kept beats yield chased when risk runs."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
