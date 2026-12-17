import argparse
import sys
from pathlib import Path

from prdlint.findings import exit_code, format_finding, summary
from prdlint.linter import lint
from prdlint.parser import parse_headings


def main(argv=None):
    parser = argparse.ArgumentParser(prog="prdlint", description="Lint a Markdown PRD.")
    parser.add_argument("file", help="path to a Markdown file")
    parser.add_argument("--headings", action="store_true", help="print the headings and exit")
    args = parser.parse_args(argv)

    path = Path(args.file)
    if not path.is_file():
        print(f"error: file not found: {path}", file=sys.stderr)
        return 2

    text = path.read_text(encoding="utf-8")

    if args.headings:
        for level, title, line in parse_headings(text):
            print(f"{line}: {'#' * level} {title}")
        return 0

    findings = lint(text)
    for finding in findings:
        print(format_finding(finding))
    print(summary(findings))
    return exit_code(findings)
