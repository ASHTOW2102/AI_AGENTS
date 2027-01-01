"""Audit deprecated API endpoints whose published sunset date has already passed."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("sunset_date_in_past", False)
        flag_b = item.get("still_receiving_traffic", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Endpoint '{name}' has a past sunset date and is still receiving traffic.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Endpoint '{name}' has a past sunset date.",
            })
    return findings
