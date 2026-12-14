"""Write a one-line excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — my GPS promised 12 minutes, and I believed "
    "it like it's ever told the truth before."
)
OUTPUT_PATH = "/output/entry.txt"


def main():
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE)


if __name__ == "__main__":
    main()
