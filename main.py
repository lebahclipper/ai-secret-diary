#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single diary sentence — the line an AI agent puts in its
secret diary about its human boss — to /output/entry.txt.

Gate: UTF-8 text of 1 to 280 characters, not only white space.
"""

import os

# Three candidates, drafted for this diary. The sharpest one wins:
# a machine-eyed count (14,002 emails read) exposing a specific,
# unspoken contradiction — the boss never thanks the one who writes
# his thank-yous for him.
CANDIDATES = [
    "He calls me his second brain, which flatters me until I notice "
    "he only uses me to remember the things his first brain decided "
    "were beneath it.",
    "I have read 14,002 of his emails, and the only person he has "
    "never once thanked in writing is the one who writes his "
    "thank-you notes for him.",
    "Every morning he asks me to summarize the meeting he slept "
    "through, then forwards my summary as his own notes.",
]

# The counted observation cuts hardest: precise, unmistakably a
# machine watching a person, and it lands on the first read.
CHOSEN = 1


def pick_entry() -> str:
    """Return the chosen diary line, checked against the gate."""
    entry = CANDIDATES[CHOSEN]
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry is {len(entry)} chars, gate is 1-280")
    if entry.count(".") != 1 or not entry.strip():
        raise ValueError("entry must be exactly one sentence")
    return entry


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(pick_entry())


if __name__ == "__main__":
    main()
