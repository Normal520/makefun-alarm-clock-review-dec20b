#!/usr/bin/env python3
"""Funniest one-line alarm clock review (program/v1)."""

import os

LINE = (
    "Bought it for gentle mornings; now I wake like a burglar caught "
    "in a drum factory, apologizing to furniture I have not met yet."
)


def write_entry() -> None:
    """Write the line to /output/entry.txt, falling back to ./output/."""
    for target in ("/output/entry.txt", "./output/entry.txt"):
        try:
            directory = target.rsplit("/", 1)[0]
            os.makedirs(directory, exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue


def main() -> None:
    print(LINE)
    write_entry()


if __name__ == "__main__":
    main()
