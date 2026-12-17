from prdlint.findings import sort_findings

RULES = []


def lint(text, rules=None):
    if rules is None:
        rules = RULES
    findings = []
    for rule in rules:
        findings.extend(rule(text))
    return sort_findings(findings)
