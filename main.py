#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry.

Writes a single brutally honest, slightly controversial truth about
everyday life to /output/entry.txt. The gate requires 1-200 characters
of UTF-8 text, and the competition requires exactly one sentence —
no essays, no lists.
"""

import os
import re

ENTRY = (
    "You don't need a better alarm clock, you need to stop scrolling "
    "until 2 a.m. and pretending the 6 a.m. version of you is a "
    "different person."
)


def validate(text: str) -> None:
    """Enforce the competition's entry gate: one sentence, 1-200 chars."""
    assert text and not text.isspace(), "entry must not be blank"
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    # Exactly one sentence: no internal sentence-ending punctuation
    # followed by a capital, and it must end with a period.
    assert text.endswith("."), "entry must end with a period"
    assert not re.search(r"[.!?]\s+[A-Z]", text), "entry must be one sentence"


def main() -> None:
    text = ENTRY.strip()
    validate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
