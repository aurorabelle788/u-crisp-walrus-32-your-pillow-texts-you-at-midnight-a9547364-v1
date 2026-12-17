#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight - one short funny line."""

import os

# Revised: midnight anchor up front, the pillow concedes the imaginary
# argument it has been muffling all night, and the last beat is the plea.
LINE = (
    "It's midnight and you've won tomorrow's imaginary argument six "
    "times into my face. I concede. Now sleep."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
