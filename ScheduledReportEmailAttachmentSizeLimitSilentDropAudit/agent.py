"""Audit scheduled report emails for silent attachment drops past the mail size limit."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("attachment_can_exceed_mail_limit", False)
        flag_b = item.get("failure_not_reported_to_recipient", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Report '{name}' can exceed the mail size limit and the drop is not reported to the recipient.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Report '{name}' can exceed the mail size limit.",
            })
    return findings
