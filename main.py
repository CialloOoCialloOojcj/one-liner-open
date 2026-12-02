#!/usr/bin/env python3
"""One-liner joke printer.

Reads the winning one-liner from one-liner.txt and prints it.
Usage:
    python3 main.py                  print the one-liner
    python3 main.py other.txt        print the first line of another file
    python3 main.py --line N         print line N of the file (1-based)
    python3 main.py --help           show this help
"""

import sys


def load_lines(path):
    with open(path, encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def main(argv) -> int:
    args = [a for a in argv if a != "--help"]
    if "--help" in argv:
        print(__doc__.strip())
        return 0
    line_no = 1
    if "--line" in args:
        i = args.index("--line")
        line_no = int(args[i + 1])
        del args[i:i + 2]
    path = args[0] if args else "one-liner.txt"
    lines = load_lines(path)
    if not lines:
        print("(nothing to say — the file is empty)")
        return 0
    print(lines[min(max(line_no, 1), len(lines)) - 1])
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
