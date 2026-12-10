#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message with a realistic error code
to /output/entry.txt.
"""

import os

ENTRY = (
    # One sentence, 23 words, 142 characters, with a realistic error code.
    "ERROR 0x4A11F: Your alarm clock filed for overtime, "
    "your motivation is still buffering, and your 7 a.m. meeting "
    "has been rescheduled to never."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
