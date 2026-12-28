"""Smoke Detector Restaurant Review — make.fun entry (final push).

Writes the detector's one-star review line to entry.txt in the output
directory (/output by default, or $MAKEFUN_OUTPUT_DIR when set).
The line must stay a single line of at most 180 characters.
"""

import os
import sys

LINE = (
    "One star: I screamed 'fire' for nine minutes, he pressed hush and "
    "served the charcoal anyway — I'm a smoke detector, not a snooze "
    "button for arson."
)


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 180, len(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
