"""Soup. Boiled. Dry.

Entry for the make.fun bounty: a smoke detector leaves a one-star
restaurant review of the kitchen it watches over.
"""

import os

LINE = "★☆☆☆☆ The soup boiled dry. Soup. Boiled. Dry. I rest my case."
MAX_CHARS = 180
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    """Write the single-line review to /output/entry.txt as UTF-8."""
    assert LINE.strip(), "entry line must not be empty"
    assert len(LINE) <= MAX_CHARS, "entry line exceeds the character limit"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
