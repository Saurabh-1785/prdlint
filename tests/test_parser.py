from prdlint.parser import parse_headings


def test_parse_headings_returns_level_title_and_line():
    text = "# Title\n\nSome text\n## Problem\n"
    assert parse_headings(text) == [(1, "Title", 1), (2, "Problem", 4)]


def test_parse_headings_requires_space_after_hashes():
    assert parse_headings("#hashtag\n") == []
