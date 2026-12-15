"""Missed the 9 AM Call? Best One-Line Excuse Wins.

Writes one original one-line excuse to /output/entry.txt.
The line: one concrete detail (locked in the stairwell, 8:57) plus a
deadpan irony twist (the only key-holder was on the call itself).
No alarm clock, no traffic, no oversleeping.
"""

import os

LINE = "Sorry \u2014 locked in the stairwell since 8:57; the only person with a key was on the call I missed."


def main():
    # The grader reads /output as another user, so the file must be
    # world-readable: set the umask before writing (no chmod in entry code).
    os.umask(0o022)
    if not 1 <= len(LINE) <= 120:
        raise ValueError("entry line must be 1-120 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
