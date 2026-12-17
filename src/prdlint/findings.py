from dataclasses import dataclass


@dataclass(frozen=True)
class Finding:
    level: str  # "ERROR" or "WARN"
    message: str
    line: int | None = None


def _count(number, word):
    return f"{number} {word}" if number == 1 else f"{number} {word}s"


def summary(findings):
    errors = sum(1 for f in findings if f.level == "ERROR")
    warnings = sum(1 for f in findings if f.level == "WARN")
    return f"{_count(errors, 'error')}, {_count(warnings, 'warning')}"


def exit_code(findings):
    return 1 if any(f.level == "ERROR" for f in findings) else 0


def format_finding(finding):
    if finding.line is None:
        return f"{finding.level} {finding.message}"
    return f"line {finding.line}: {finding.level} {finding.message}"


def sort_findings(findings):
    return sorted(findings, key=lambda f: (f.line is not None, f.line or 0))
