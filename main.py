#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

A program that writes one line -- the review a cat would write about its
human's life choices -- to /output/entry.txt. One line, at most 199
characters, in the cat's own voice: rent, food, dating, all judged by the
one who actually runs the house.

The line was chosen after a DeepSeek review of three candidates: this one
won for the strongest cat voice, the escalating three-beat list, and the
two-star verdict buttoned with a sunbeam.
"""

import os

MAX_CHARS = 199

LINE = (
    "My human pays rent for a home I rule, buys food I refuse, "
    "and dates people who fear me. "
    "I give his life 2 stars: great sunbeam, though."
)


def main() -> None:
    text = LINE.strip()
    # The gate counts the whole file, trailing newline included, so the
    # line itself must stay under the cap with room to spare.
    assert 1 <= len(text) + 1 <= MAX_CHARS, (
        f"entry file would be {len(text) + 1} chars, must be 1-{MAX_CHARS}"
    )
    assert text and not text.isspace()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
