#!/usr/bin/env python3
"""Rename the Planet.

Entry for make.fun bounty u-motasimfuad-rename-the-planet-094b0369:
one line, under 200 characters, that gives a planet of our solar
system a funny new name and says why in the same breath.

The program writes the line to /output/entry.txt using the Python
standard library alone: no network, no third-party packages, no
randomness, no timestamps. Both runs write byte-identical output.
"""

import os

LINE = "Jupiter is now 'Eternal Monday': its Great Red Spot is a storm that has raged for over 300 years and still hasn't clocked out."


def build():
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


if __name__ == "__main__":
    print(build())
