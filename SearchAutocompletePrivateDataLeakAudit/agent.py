"""Audit search autocomplete suggestion sources for ones drawing on private or restricted records."""
from typing import Any


def audit(indexes: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for idx in indexes:
        name = idx.get("name", "<unknown>")
        suggestions_drawn_from_all_users = idx.get("suggestions_drawn_from_all_users", False)
        filters_by_requester_permissions = idx.get("filters_by_requester_permissions", False)
        includes_private_records = idx.get("includes_private_records", False)

        if suggestions_drawn_from_all_users and includes_private_records and not filters_by_requester_permissions:
            findings.append({
                "severity": "high",
                "issue": f"Autocomplete index '{name}' suggests terms from private records across all users without permission filtering.",
            })
        elif suggestions_drawn_from_all_users and not filters_by_requester_permissions:
            findings.append({
                "severity": "medium",
                "issue": f"Autocomplete index '{name}' suggests terms across all users without permission filtering.",
            })
    return findings
