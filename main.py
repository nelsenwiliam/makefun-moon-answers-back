#!/usr/bin/env python3
"""The Moon Finally Answers Back.

Writes the Moon's one-line comeback to /output/entry.txt.
Pure stdlib; no input, no network, no randomness.
"""

import os

LINE = (
    "You howl, you wish, you promise \u2014 four billion years of it, "
    "and not one of you has ever asked how I'm doing."
)


def main() -> None:
    # The gate requires 1-240 characters of non-whitespace UTF-8 text.
    assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
