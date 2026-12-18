"""Audit bulk email templates for missing unsubscribe links."""
from typing import Any


def audit(templates: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for template in templates:
        name = template.get("name", "<unknown>")
        has_unsubscribe_link = template.get("has_unsubscribe_link", False)
        is_marketing_email = template.get("is_marketing_email", False)
        recipient_count = template.get("recipient_count", 0)

        if is_marketing_email and not has_unsubscribe_link and recipient_count > 1000:
            findings.append({
                "severity": "high",
                "issue": f"Marketing template '{name}' with {recipient_count} recipients has no unsubscribe link.",
            })
        elif is_marketing_email and not has_unsubscribe_link:
            findings.append({
                "severity": "medium",
                "issue": f"Marketing template '{name}' has no unsubscribe link.",
            })
    return findings
