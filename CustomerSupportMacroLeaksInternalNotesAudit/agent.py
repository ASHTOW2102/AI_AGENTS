"""Audit customer support canned macros for leaking internal notes."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("includes_internal_notes_placeholder", False)
        flag_b = item.get("sent_directly_to_customer", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Macro '{name}' includes an internal-notes placeholder and is sent directly to the customer.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Macro '{name}' includes an internal-notes placeholder.",
            })
    return findings
