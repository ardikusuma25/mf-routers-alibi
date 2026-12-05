#!/usr/bin/env python3
"""make.fun entry: The Router's Alibi.

Writes a single line to entry.txt in the output directory.
"""
import os
from pathlib import Path

LINE = "I rebooted during your final interview because my wellness app said stand up and stretch — I take my health seriously, even mid-sentence."


def write_entry() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    with open(output_dir / "entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    write_entry()
