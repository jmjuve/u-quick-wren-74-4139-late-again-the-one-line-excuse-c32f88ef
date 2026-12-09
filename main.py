#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the one-line excuse to /output/entry.txt.
"""

import os

ENTRY = "The bus stopped for a duck crossing, and nobody on board was brave enough to honk at a duck."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
