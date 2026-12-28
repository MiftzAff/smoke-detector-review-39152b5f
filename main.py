"""Smoke Detector Restaurant Review — make.fun entry (final push).

The detector reviews the kitchen it watches: it screamed "fire" for
nine minutes, the cook pressed hush and served the charcoal anyway,
so the detector refuses to be treated as a snooze button for arson.
That hush-button mechanism is the whole joke — the one safety device
in the room being muted like an alarm clock while the food burns.

Writes exactly that one-star review line, UTF-8, to entry.txt in the
output directory (/output by default, or $MAKEFUN_OUTPUT_DIR).
The line stays a single line of at most 180 characters.
"""

import os
import sys

MAX_CHARS = 180
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"

LINE = (
    "One star: I screamed 'fire' for nine minutes, he pressed hush and "
    "served the charcoal anyway — I'm a smoke detector, not a snooze "
    "button for arson."
)


def validated_line() -> str:
    """Return the review line after checking the format caps.

    The detector's verdict is one star, stated up front, and the
    hush-button punchline closes the line, so both ends are checked
    as well as the single-line and length caps.
    """
    line = LINE.strip()
    assert line, "review line must not be empty"
    assert "\n" not in line, "review must be one line"
    assert len(line) <= MAX_CHARS, "review line exceeds the cap"
    assert line.startswith("One star:"), "review must open with the rating"
    assert line.endswith("arson."), "review must end on the punchline"
    return line


def output_path() -> str:
    """Resolve entry.txt under MAKEFUN_OUTPUT_DIR or /output."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, OUTPUT_FILENAME)


def main() -> int:
    """Write the one-line review as UTF-8 and report success."""
    line = validated_line()
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
