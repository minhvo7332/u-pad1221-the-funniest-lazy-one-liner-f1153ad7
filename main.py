#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one lazy one-liner to /output/entry.txt.
Stdlib only. No network, no secrets, no input files.
"""

# Competition gate: entry.txt must be UTF-8, 1-200 chars, a single line.
# The counted 214 is the joke's misdirect: it sounds like workouts first.

import os

ENTRY = "My $39 gym membership's been used 214 times \u2014 every one of them me sitting in the parking lot eating fries, judging the people actually going in."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
