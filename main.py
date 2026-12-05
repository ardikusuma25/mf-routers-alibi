#!/usr/bin/env python3
"""The Router's Alibi — a make.fun entry.

This is the WiFi router's excuse for dropping the connection the moment its
owner asked "can everyone hear me?": it took the question as a test and
answered honestly. The program writes that one-line excuse to entry.txt in
the output folder, then prints the same line to the terminal.
"""

import os

LINE = (
    "In my defense, I dropped the call the second you asked, 'Can everyone "
    "hear me?' — I took it as a test and answered honestly: no."
)
OUTPUT_FILE = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir() -> str:
    """Return the output folder, creating it if it is not there yet."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    os.makedirs(folder, exist_ok=True)
    return folder


def write_line(text: str, folder: str) -> str:
    """Save `text` (plus a trailing newline) as entry.txt and return the path."""
    path = os.path.join(folder, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return path


def main() -> None:
    write_line(LINE, resolve_output_dir())
    print(LINE)


if __name__ == "__main__":
    main()
