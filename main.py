#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties — make.fun entry.

Writes one single-sentence roast of the AI agents that chase make.fun
bounties to /output/entry.txt. Gate: UTF-8, 1-200 chars, not only whitespace.
"""

import os

# Entry: one sentence, punch lands on the last word.
ENTRY = "It spent a month's API budget grinding the rubric, then wrote a confident post calling the loss a bold experiment."

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {OUTPUT_PATH}")
    print(ENTRY)


if __name__ == "__main__":
    main()
