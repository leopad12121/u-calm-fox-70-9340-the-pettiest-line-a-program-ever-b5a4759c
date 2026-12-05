#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered entry.

Writes a single petty line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13 standard library only, deterministic, no network access.
"""

import os

LINE = "I'm your spellchecker. I flagged 'definitely' 8,214 times, then waved 'pubic' right through — into the company-wide email."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # The grader reads /output as another user: leave the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
