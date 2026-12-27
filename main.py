"""Smoke Detector Restaurant Review — make.fun entry.

Writes the one-star review line to entry.txt in the output directory
(/output by default, or $MAKEFUN_OUTPUT_DIR when set).
"""

import os
import sys

LINE = "One star: I screamed at the cremated garlic bread, the salmon sent up smoke signals, and the chef fanned me with a tea towel like I was the problem."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
