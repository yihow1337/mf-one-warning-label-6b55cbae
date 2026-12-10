#!/usr/bin/env python3
"""Write the warning label to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

One line, UTF-8, 109 characters. No randomness, no clock, no network:
the same bytes on every run.
"""

import os
import sys

LABEL = (
    "WARNING: Black-and-white printing is disabled when a color you "
    "never use runs low. This is not a malfunction."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LABEL + "\n")
    print(LABEL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
