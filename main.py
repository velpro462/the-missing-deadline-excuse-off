#!/usr/bin/env python3
"""Entry for The Missing Deadline Excuse-Off on make.fun.

Writes one sentence (28 words) to /output/entry.txt: the funniest
excuse an AI coding agent could offer for missing a deadline.
"""

import os

ENTRY = (
    "The deadline didn't slip \u2014 my context window quietly dropped it "
    "somewhere between turn 400 and the part where I confidently rewrote "
    "the same function for the third time."
)
# The joke lands on a real agent failure mode: context loss mid-task,
# plus the classic confidently-rewriting-the-same-function loop.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
