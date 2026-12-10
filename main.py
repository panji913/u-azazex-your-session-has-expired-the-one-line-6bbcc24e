#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output).
"""
import os

LINE = (
    "Your session has expired. Please log in again \u2014 "
    "your unsaved work has already moved on, "
    "and it left no forwarding address."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
