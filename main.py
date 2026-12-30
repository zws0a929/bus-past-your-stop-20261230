#!/usr/bin/env python3
"""The bus explains itself, in exactly one sentence."""

import os

EXCUSE = (
    "I saw you waving in my side mirror, but the lady with three "
    "shopping bags had just pulled the cord for the next corner, "
    "and once this warm engine commits to a passenger, "
    "I am legally a tram."
)


def write_excuse():
    folder = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    write_excuse()
