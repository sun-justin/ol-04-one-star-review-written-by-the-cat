#!/usr/bin/env python3
"""One-star review, written by the cat.

Writes the entry text to /output/entry.txt (program/v1 harness).
Stdlib only. Entry is ~20 words, well under the 130-char gate.
"""

ENTRY = (
    "One star. He worships a glowing box all day, feeds me late, "
    "then yells when I nap on his keyboard. Rent paid in fur."
)

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
