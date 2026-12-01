#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one single-sentence excuse for missing the morning standup
meeting to /output/entry.txt and prints it.
Pure standard library only.
"""

import os

LINE = (
    "I missed standup because my phone's autocorrect turned the meeting "
    "link into a goat auction livestream, and I stayed to see who won."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
