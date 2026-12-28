"""Smoke Detector Restaurant Review — make.fun entry (final push).

The detector is the only honest reviewer this kitchen will ever
get, and it knows it. It screamed "fire" for nine minutes, the cook pressed hush
and served the charcoal anyway, and now it refuses the role it
was given: a snooze button for arson. That hush button is the
whole joke — the one safety device in the room, muted like an
alarm clock while dinner burns behind it.

Writes exactly that one-star review line, UTF-8 with a trailing
newline, to entry.txt in the output directory (/output by
default, or $MAKEFUN_OUTPUT_DIR). Single line, at most 180 chars.
"""

import os
import sys

MAX_CHARS = 180
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
RATING = "One star:"
PUNCHLINE_END = "arson."

LINE = (
    "One star: I screamed 'fire' for nine minutes, he pressed hush and "
    "served the charcoal anyway — I'm a smoke detector, not a snooze "
    "button for arson."
)


def validated_line() -> str:
    """Return the review line after checking caps and both beats.

    The rating opens the line and the arson punchline closes it,
    so both ends are checked as well as the single-line cap.
    """
    line = LINE.strip()
    assert line, "review line must not be empty"
    assert "\n" not in line, "review must be one line"
    assert len(line) <= MAX_CHARS, "review line exceeds the cap"
    assert line.startswith(RATING), "review must open with the rating"
    assert line.endswith(PUNCHLINE_END), "review must end on the punchline"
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
