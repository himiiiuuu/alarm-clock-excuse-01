#!/usr/bin/env python3
"""Alarm clock excuse entry.

Writes one line, in the alarm clock's own voice, to
/output/entry.txt for the make.fun judge.
"""

import os

LINE = (
    "Sorry, my battery died at 6:59, one minute before my shift — "
    "after a week of being thrown at your wall every morning, "
    "I'm calling that a workplace injury."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
