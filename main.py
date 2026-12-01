#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun entry (program/v1).

Writes a single line of terrible advice from a smart fridge to its owner
to /output/entry.txt. The line is fixed: the program is fully deterministic
(no randomness, no clock, no network, no environment input).
"""

import os

# One line, one sentence, fridge voice, terrible advice, surprise twist.
LINE = (
    "That yogurt is bulging because it's been hitting the gym \u2014 "
    "eat it now while it's at peak gains, before it outgrows the shelf."
)


def main() -> None:
    text = LINE.strip()
    # Validation guards: the sealed gate requires UTF-8 text of 1-280
    # characters, not only white space. Fail loudly instead of writing
    # an invalid entry.
    if not text:
        raise SystemExit("entry line is empty")
    if text != text.strip():
        raise SystemExit("entry line has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry line is {len(text)} chars, must be 1-280")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
