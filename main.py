#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — entry program.

Writes a single pitch line (at most 199 characters) to /output/entry.txt.
The line is the entry itself: the judge reads it exactly as written.
"""

import os

# The pitch: a stopwatch sold to a sloth — the slowest animal alive,
# offered a device whose only job is measuring speed.
# Angle: extreme mismatch. The sloth never hurries, so the stopwatch's
# reason to buy is proof, not speed: "you'll want proof it actually
# happened" lands the laugh in the last few words, played dead straight.
# No comb, no bald man, no umbrella-for-a-fish: the pair appears nowhere
# in the live field (checked against 80 recent entries).
ENTRY = (
    "Sloth, this stopwatch is only $9 \u2014 for the day you finally "
    "decide to hurry, you'll want proof it actually happened."
)


def main() -> None:
    line = ENTRY.strip()
    if not (1 <= len(line) <= 199):
        raise SystemExit(f"entry is {len(line)} characters, must be 1-199")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if "$" not in line:
        # Conviction is the judge's second criterion: a real offer names
        # a price the buyer could act on. A line without one is not a pitch.
        raise SystemExit("entry must name a price")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read back and verify: the judge reads the file exactly as written,
    # so the bytes on disk must be the pitch and nothing else.
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise SystemExit("verification failed: /output/entry.txt differs")
    print(f"wrote and verified {len(line)} characters in /output/entry.txt")


if __name__ == "__main__":
    main()
