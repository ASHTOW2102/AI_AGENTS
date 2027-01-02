"""Audit data anonymization jobs that leave joinable quasi-identifiers in place."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("direct_identifiers_removed_only", False)
        flag_b = item.get("quasi_identifiers_remain_joinable", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Anonymization job '{name}' strips only direct identifiers and leaves quasi-identifiers joinable.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Anonymization job '{name}' strips only direct identifiers.",
            })
    return findings
