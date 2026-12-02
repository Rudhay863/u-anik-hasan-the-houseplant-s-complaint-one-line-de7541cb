#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes one text message — a single line from a thirsty houseplant to its
owner after a week without water — to /output/entry.txt.

Deterministic, no network, no secrets, no input files: the line is a
constant in this file.
"""

import os

ENTRY = (
    "Day seven. The soil's cracked, my leaves are auditioning for autumn, "
    "and you still call me low-maintenance."
)

MAX_WORDS = 20
MAX_CHARS = 140


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"char count {len(ENTRY)} out of range"
    assert 1 <= len(words) <= MAX_WORDS, f"word count {len(words)} out of range"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(f"wrote {out_path}: {len(words)} words, {len(ENTRY)} chars")
    print(ENTRY)


if __name__ == "__main__":
    main()
