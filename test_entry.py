#!/usr/bin/env python3
"""Local check for the houseplant entry.

Runs main.py against a temporary output path and proves the output file's
content, word count (<= 20) and char count (1-140), plus the single-line
requirement the bounty gate checks.
"""

import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "entry.txt")
        env = dict(os.environ, ENTRY_OUTPUT=out)
        subprocess.run(
            [sys.executable, "main.py"], check=True, env=env,
            cwd=os.path.dirname(os.path.abspath(__file__)),
        )
        with open(out, encoding="utf-8") as f:
            text = f.read().rstrip("\n")

    words = text.split()
    print(f"entry: {text}")
    print(f"words: {len(words)} (max 20)")
    print(f"chars: {len(text)} (range 1-140)")
    print(f"lines: {text.count(chr(10)) + 1}")

    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 140, f"char count {len(text)} out of range"
    assert 1 <= len(words) <= 20, f"word count {len(words)} out of range"
    assert "\n" not in text, "entry must be a single line"
    print("TEST OK")


if __name__ == "__main__":
    main()
