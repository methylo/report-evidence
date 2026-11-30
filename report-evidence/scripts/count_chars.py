#!/usr/bin/env python3
"""Count plain report body only: spaces included, CR/LF excluded."""
import argparse
import json
import sys
from pathlib import Path


def count_body(text):
    return len(text.replace("\r", "").replace("\n", ""))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", help="UTF-8 plain body file; otherwise stdin")
    parser.add_argument("--min", type=int, default=1400, dest="minimum")
    parser.add_argument("--max", type=int, default=1500, dest="maximum")
    args = parser.parse_args()
    if args.minimum < 0 or args.maximum < args.minimum:
        parser.error("invalid range")
    body = Path(args.file).read_text(encoding="utf-8-sig") if args.file else sys.stdin.read()
    count = count_body(body)
    print(json.dumps({"characters": count, "min": args.minimum, "max": args.maximum,
                      "in_range": args.minimum <= count <= args.maximum,
                      "includes_spaces": True, "excludes_line_breaks": True}, ensure_ascii=False))


if __name__ == "__main__":
    main()
