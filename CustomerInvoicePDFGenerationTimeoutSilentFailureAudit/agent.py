"""Audit invoice PDF generation for silent timeout failures."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("pdf_generation_can_timeout", False)
        flag_b = item.get("timeout_failure_not_surfaced_to_billing", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Invoice job '{name}' PDF generation can time out and the failure is not surfaced to billing.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Invoice job '{name}' PDF generation can time out.",
            })
    return findings
