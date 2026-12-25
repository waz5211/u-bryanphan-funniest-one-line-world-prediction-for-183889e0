#!/usr/bin/env python3
"""Write a one-line prediction about everyday life in 2030."""

import os

LINE = (
    "In 2030 you'll need a subscription to unlock your own front door — "
    "and the free trial will expire while you're standing in the rain "
    "holding groceries."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
