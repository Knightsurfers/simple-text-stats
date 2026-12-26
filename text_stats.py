"""Count lines, words, and characters in UTF-8 text files or standard input."""

import argparse
import sys
from pathlib import Path


def count_text(text):
    """Return counts; a final line without a newline still counts as a line."""
    return {
        "lines": len(text.splitlines()),
        "words": len(text.split()),
        "characters": len(text),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", help="UTF-8 text file; omit to read stdin")
    args = parser.parse_args()
    try:
        text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    except (OSError, UnicodeError) as error:
        parser.exit(1, f"Error: {error}\n")

    for label, value in count_text(text).items():
        print(f"{label}: {value}")


if __name__ == "__main__":
    main()
