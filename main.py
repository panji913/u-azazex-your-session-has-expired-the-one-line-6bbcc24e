#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

A make.fun bounty entry (@panji913) that rewrites the classic
"your session has expired, please log in again" notice as a single
funny, painful line.

The program writes exactly that one line to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``) and also
prints it to stdout, so the file content and the printed output
always agree.
"""

import os
import sys

# The entry line, kept as separate fragments so the pieces stay
# readable while the joined result stays byte-identical.
_LINE_PARTS = (
    "Your session has expired. Please log in again \u2014 ",
    "your unsaved work has already moved on, ",
    "and it left no forwarding address.",
)

# Bounty limit: the entry must be at most 199 characters.
MAX_LINE_LENGTH = 199

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def build_line() -> str:
    """Join the fragments into the single entry line."""
    line = "".join(_LINE_PARTS)
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} characters, "
            f"over the {MAX_LINE_LENGTH} limit"
        )
    return line


def write_entry(line: str, out_dir: str) -> str:
    """Write ``line`` plus a trailing newline to entry.txt.

    Returns the full path of the file that was written.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def main() -> int:
    line = build_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    write_entry(line, out_dir)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
