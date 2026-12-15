import argparse
import sys
from pathlib import Path

from prdlint.parser import parse_headings


def main(argv=None):
    parser = argparse.ArgumentParser(prog="prdlint", description="Lint a Markdown PRD.")
    parser.add_argument("file", help="path to a Markdown file")
    args = parser.parse_args(argv)

    path = Path(args.file)
    if not path.is_file():
        print(f"error: file not found: {path}", file=sys.stderr)
        return 2

    text = path.read_text(encoding="utf-8")
    for level, title, line in parse_headings(text):
        print(f"{line}: {'#' * level} {title}")
    return 0
