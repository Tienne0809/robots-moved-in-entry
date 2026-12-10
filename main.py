#!/usr/bin/env python3
"""The Robots Moved In: one-line joke entry.

Writes a single-line joke about robots quietly taking over everyday life
to /output/entry.txt. Deterministic, no network, no input files.
"""

import os

JOKE = (
    "My robot vacuum mapped my apartment, learned my routine, and now cleans "
    "around the pizza box like it's preserving evidence \u2014 and honestly, "
    "Judge, it has a point."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
