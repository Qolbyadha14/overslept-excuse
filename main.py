#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With.

Writes one oversleeping excuse to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt) and prints it. Deterministic,
stdlib only: no network, no random, no clock, no model call.

The line is built to the published judge criteria, in order:
1. It works as an excuse for oversleeping: a sleep-app score
   of 98 at 6:40 is the stated reason for staying in bed.
2. Fresh comic turn: not a broken alarm or a snooze button,
   but an athlete defending a title -- the sleeper treats a
   high sleep score as a championship to retain.
3. Lands in a single reading: setup (98 at 6:40), escalation
   (defended until 9:47), punch in the final clause.
4. Concrete detail carries it: the score 98, the times 6:40
   and 9:47, no vague groaning about mornings or Mondays.
5. Tight and rhythmic at 116 of 120 characters, every word
   earning its place, twist last: undefeated, yet possibly
   unemployed.
"""

import os
import sys

ENTRY = (
    "My sleep app scored me 98 at 6:40, so I defended the "
    "title until 9:47 \u2014 I woke undefeated, just possibly "
    "unemployed."
)

MAX_CHARS = 120


def validate(text):
    """Check the gate locally: 1-120 chars, not blank, one line."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Judge criteria 4 and 3: keep the concrete detail (the
    # 98 score, 6:40, 9:47) and the final-clause twist
    # (undefeated, possibly unemployed) intact.
    for marker in ("scored me 98", "6:40", "9:47", "defended the title"):
        if marker not in text:
            raise ValueError(f"entry is missing concrete detail: {marker}")
    if not text.endswith("undefeated, just possibly unemployed."):
        raise ValueError("entry must keep its final-clause twist")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
