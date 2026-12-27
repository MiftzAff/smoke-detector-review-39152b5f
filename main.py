"""Writes the smoke detector's one-line review to /output/entry.txt."""

import os

LINE = "★☆☆☆☆ The soup boiled dry. Soup. Boiled. Dry. I rest my case."


def main() -> None:
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
