"""Funniest Error Message for Real Life Wins: one deadpan error line.

Two necklace chains left in the same drawer overnight tangle into a
single knot by morning, so the entry reports that conflict the way a
system would: HTTP 409, the code for two things claiming one state.
"""

import os
import sys

ENTRY_TEXT = (
    "ERR_NECKLACE_409: two chains shared a drawer overnight "
    "and woke up legally married."
)

MAX_CHARS = 180
MAX_WORDS = 25


def gate_check(text):
    """Return True only for a valid one-sentence error message."""
    if not text or not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if len(text) > MAX_CHARS:
        return False
    if len(text.split()) > MAX_WORDS:
        return False
    if not text.startswith("ERR_"):
        return False
    if not text.endswith("."):
        return False
    # Exactly one sentence: the only full stop is the final one.
    if text.count(".") != 1:
        return False
    return True


def main():
    # Gate first: an invalid line must never reach entry.txt.
    if not gate_check(ENTRY_TEXT):
        print("entry failed the gate check", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
