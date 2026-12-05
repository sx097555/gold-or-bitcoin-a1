#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt answering:
a year from today, will gold or Bitcoin be the better store of value,
and why? The pick is gold, argued from the demand side: central banks
bought 321 tonnes in Q3 2026 (+42% year-on-year, World Gold Council)
even as gold sat a third below its $5,590 January 2026 peak, while
Bitcoin fell nine straight weeks with a record $4bn of realized losses
on 3 December 2026. Patient, no-exit-date buyers beat forced sellers.
"""

import os

ENTRY = (
    "Gold: a third off its $5,590 January peak, yet central banks still "
    "bought 321t in Q3 \u2014 patient buyers beat Bitcoin's record capitulation."
)

MAX_CHARS = 140


def main() -> None:
    # The gate requires UTF-8 text of 1-140 characters, a single line.
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, must be 1-{MAX_CHARS}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
