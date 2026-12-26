"""Audit feature-flag targeting rules for overlapping conditions that resolve inconsistently depending on rule order."""
from typing import Any


def audit(flags: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for flag in flags:
        name = flag.get("name", "<unknown>")
        has_overlapping_rules = flag.get("has_overlapping_rules", False)
        overlapping_rules_return_different_values = flag.get("overlapping_rules_return_different_values", False)
        affects_billing_logic = flag.get("affects_billing_logic", False)

        if has_overlapping_rules and overlapping_rules_return_different_values and affects_billing_logic:
            findings.append({
                "severity": "high",
                "issue": f"Flag '{name}' affecting billing logic has overlapping targeting rules that return different values depending on order.",
            })
        elif has_overlapping_rules and overlapping_rules_return_different_values:
            findings.append({
                "severity": "medium",
                "issue": f"Flag '{name}' has overlapping targeting rules that return different values depending on order.",
            })
    return findings
