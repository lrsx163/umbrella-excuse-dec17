#!/usr/bin/env python3
"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry — one gust flipped my cousin inside-out at the bus stop, "
    "so I entered witness protection and now live rent-free under "
    "your brother's couch."
)
# Entry gate: single line, 145 characters excluding the trailing newline,
# written verbatim to /output/entry.txt with mode 0644.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
