from prdlint.findings import Finding, exit_code, format_finding, sort_findings, summary


def test_summary_counts_errors_and_warnings():
    findings = [Finding("ERROR", "a"), Finding("WARN", "b"), Finding("WARN", "c")]
    assert summary(findings) == "1 error, 2 warnings"


def test_summary_uses_singular_and_plural():
    assert summary([]) == "0 errors, 0 warnings"
    assert summary([Finding("ERROR", "a"), Finding("ERROR", "b")]) == "2 errors, 0 warnings"
    assert summary([Finding("WARN", "a")]) == "0 errors, 1 warning"


def test_exit_code_is_1_only_when_there_is_an_error():
    assert exit_code([]) == 0
    assert exit_code([Finding("WARN", "a")]) == 0
    assert exit_code([Finding("WARN", "a"), Finding("ERROR", "b")]) == 1


def test_format_finding_with_and_without_line():
    assert format_finding(Finding("ERROR", "missing")) == "ERROR missing"
    assert format_finding(Finding("WARN", "vague", 14)) == "line 14: WARN vague"


def test_sort_findings_puts_document_level_first_then_by_line():
    late = Finding("WARN", "a", 9)
    document_level = Finding("ERROR", "b")
    early = Finding("WARN", "c", 3)
    assert sort_findings([late, document_level, early]) == [document_level, early, late]
