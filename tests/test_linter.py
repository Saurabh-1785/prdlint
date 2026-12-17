from prdlint.findings import Finding
from prdlint.linter import lint


def test_lint_without_rules_returns_no_findings():
    assert lint("# Title\n", rules=[]) == []


def test_lint_collects_findings_from_all_rules_in_line_order():
    def first(text):
        return [Finding("WARN", "late", 5)]

    def second(text):
        return [Finding("ERROR", "early", 2), Finding("ERROR", "document")]

    assert lint("x", rules=[first, second]) == [
        Finding("ERROR", "document"),
        Finding("ERROR", "early", 2),
        Finding("WARN", "late", 5),
    ]
