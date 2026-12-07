"""YESTERDAY'S POST — a four-line pitch for an original game.

Line 1: name. Line 2: one-sentence hook. Line 3: core loop of the first
thirty seconds. Line 4: why each run would be different.

Red-team notes (selection record: 18 pitches, rubric top 4, 12 blind
duels + 4 confirmation, winner 10-0, variant strengthening 2-0, total
12-0): line 4 names BOTH what changes between runs (40 letters shuffled
across 12 houses) and what specifically draws the player back (one letter
is addressed to you, from tomorrow). The pitch escalates setup ->
consequence -> payoff -> closing beat, and closes on its strongest line.
The numbers 40 and 12 are internal game design, not claims about the
real world. The variant line 4 won its duel on clarity: the shuffle is
explicit (letters dealt across houses) and the repeated phrase is gone.
"""

import os
import sys

ENTRY = """YESTERDAY'S POST
You are a postman who delivers yesterday's mail, and every letter you deliver rewrites what happened today.
In the first thirty seconds you bike to number 12, slip a warning letter through the slot, and watch the house's lights flicker as its morning changes.
Every run shuffles the 40 letters across the 12 houses, and one letter is addressed to you, from tomorrow."""


def gate(text):
    if not isinstance(text, str):
        print("gate: entry must be text", file=sys.stderr)
        sys.exit(1)
    if not (1 <= len(text) <= 800):
        print(f"gate: entry is {len(text)} chars, must be 1-800", file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("gate: entry must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if text != text.strip():
        print("gate: entry must not start or end with whitespace", file=sys.stderr)
        sys.exit(1)
    lines = text.split("\n")
    if len(lines) != 4:
        print(f"gate: entry must be exactly 4 lines, got {len(lines)}", file=sys.stderr)
        sys.exit(1)
    if any(not line.strip() for line in lines):
        print("gate: no line may be blank", file=sys.stderr)
        sys.exit(1)
    if "\r" in text:
        print("gate: entry must not contain carriage returns", file=sys.stderr)
        sys.exit(1)


def main():
    gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
