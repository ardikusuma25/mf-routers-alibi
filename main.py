#!/usr/bin/env python3
"""The Router's Alibi — a make.fun entry.

The router gives its excuse for hanging up on a final interview: it was
following its wellness app's advice. This script drops that excuse as a
single line of text into an output folder and echoes it to the terminal.
"""

import os

LINE = (
    "I rebooted during your final interview because my wellness app said "
    "stand up and stretch — I take my health seriously, even mid-sentence."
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
