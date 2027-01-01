"""Audit customer data export archives for a reused static encryption password."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("password_is_static", False)
        flag_b = item.get("contains_pii", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Export '{name}' uses a static reused password and contains PII.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Export '{name}' uses a static reused password.",
            })
    return findings
