#!/usr/bin/env python3
"""Write the most honest warning label for humans to entry.txt.

The bounty asks for one warning label for the box of a human being: a
single line of plain text, at most 25 words, funny and painfully accurate.
This program is fully deterministic: it writes the same fixed label on
every run, with no randomness, no clock reads and no network access.
"""

import os
import sys

LABEL = "WARNING: Remembers every embarrassing thing it ever said and replays them all at 3 a.m."

MAX_CHARS = 180
MAX_WORDS = 25


def validate(label: str) -> None:
    """Fail loudly if the label would break the bounty gate."""
    if not label or not label.strip():
        raise ValueError("label is empty or only whitespace")
    if "\n" in label or "\r" in label:
        raise ValueError("label must be a single line")
    if len(label) > MAX_CHARS:
        raise ValueError(f"label is {len(label)} chars, over the {MAX_CHARS} cap")
    words = label.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"label is {len(words)} words, over the {MAX_WORDS} cap")


def main() -> int:
    validate(LABEL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")
    # Verify what actually landed on disk matches the label byte for byte.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LABEL + "\n":
        raise RuntimeError(f"{path} does not match the label after writing")
    print(f"wrote {path} ({len(LABEL)} chars, {len(LABEL.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
