#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt."""

import os

OUTPUT_PATH = "/output/entry.txt"
ENTRY_LINE = "It works on my machine — I demo from my second monitor, where error toasts render off-screen; the CEO's projector at 9:04 showed all forty."


def write_entry():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    write_entry()
