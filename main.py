#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes a single short one-star review, in the voice of a house cat,
of its owner's work-from-home setup, to /output/entry.txt.

The review is a fixed text: deterministic, no input, no randomness,
no time, no network. It is about 20 words, names a concrete
home-office grievance (evicted from the keyboard mid-nap for a
video call), and lands on a punchline (the cat is the IT department).
"""

import os

REVIEW = (
    "One star. He evicted me from his keyboard mid-nap for a video "
    "call, then blamed my hair. I am the IT department."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Stay inside the competition gate: 1 to 130 characters of UTF-8 text.
    assert 1 <= len(REVIEW) <= 130, f"review is {len(REVIEW)} chars"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")
    print(REVIEW)


if __name__ == "__main__":
    main()
