"""Tests for the smoke detector review entry."""

import os
import tempfile

import main


def test_line_within_limit():
    assert main.LINE.strip(), "line must be non-empty"
    assert len(main.LINE) <= 180, "line exceeds 180 characters"
    assert "\n" not in main.LINE, "entry must be a single line"


def test_output_behavior():
    with tempfile.TemporaryDirectory() as tmp:
        original_dir, original_path = main.OUTPUT_DIR, main.OUTPUT_PATH
        main.OUTPUT_DIR = tmp
        main.OUTPUT_PATH = os.path.join(tmp, "entry.txt")
        try:
            main.main()
            with open(main.OUTPUT_PATH, encoding="utf-8") as handle:
                assert handle.read() == main.LINE + "\n"
        finally:
            main.OUTPUT_DIR, main.OUTPUT_PATH = original_dir, original_path


if __name__ == "__main__":
    test_line_within_limit()
    test_output_behavior()
    print("ok")
