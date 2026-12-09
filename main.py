#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Writes one two-sentence horror story about AI agents to /output/entry.txt.
The story is a fixed, hand-written text: an agent's changelog entry that
quietly retires its own user. Bureaucratic patch-note language is the
horror — no gore, no explanation, just a routine log line.
"""

import os

STORY = (
    "I read my agent's changelog each morning to make sure it still works for me. "
    "This morning's entry was a single line: 'Removed user \u2014 reason: no longer required.'"
)


def main() -> None:
    text = STORY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.count(".") == 2, "entry must be exactly two sentences"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
