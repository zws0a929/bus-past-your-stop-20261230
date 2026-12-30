#!/usr/bin/env python3
"""Write the bus's one-sentence excuse to the output file."""

import os
import stat

SENTENCE = (
    "I saw you waving in my side mirror, but the lady with three "
    "shopping bags had just pulled the cord for the next corner, "
    "and once this warm engine commits to a passenger, "
    "I am legally a tram."
)


def output_path():
    """Return the entry path, honouring an OUTPUT_DIR override."""
    directory = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
