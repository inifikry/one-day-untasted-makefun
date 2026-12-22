#!/usr/bin/env python3
"""Write one elevator excuse line to /output/entry.txt."""

import os

ENTRY = (
    "I am holding between 3 and 4, doors closed, because the kid from 4 "
    "licks my Close button every school morning, and I want just one day untasted."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
