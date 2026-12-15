import re

HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")


def parse_headings(text):
    headings = []
    for number, line in enumerate(text.splitlines(), start=1):
        match = HEADING.match(line)
        if match:
            headings.append((len(match.group(1)), match.group(2), number))
    return headings
