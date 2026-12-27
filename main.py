"""Smoke detector restaurant review — one-line entry for make.fun.

Writes a single line (<=180 chars, UTF-8) to /output/entry.txt: a
scathing one-star restaurant review of dinner, written by the kitchen
smoke detector that watched it happen from the ceiling.
"""

import os

MAX_CHARS = 180
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

LINE = (
    "One star: I screamed at the cremated garlic bread, the salmon sent "
    "up smoke signals, and the chef fanned me with a tea towel like I "
    "was the problem."
)


def main() -> None:
    """Write the single-line review to /output/entry.txt as UTF-8."""
    assert len(LINE) <= MAX_CHARS, "line exceeds 180 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
