#!/usr/bin/env python3
"""One-liner joke printer.

Reads the winning one-liner from one-liner.txt and prints it.
Usage:
    python3 main.py            print the one-liner
    python3 main.py other.txt  print the first line of another file
"""

import sys


def main() -> int:
    path = sys.argv[1] if len(sys.argv) > 1 else "one-liner.txt"
    with open(path, encoding="utf-8") as f:
        line = f.readline().strip()
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
