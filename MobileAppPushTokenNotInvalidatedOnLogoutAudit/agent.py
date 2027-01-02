"""Audit mobile app push notification tokens left active after logout."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("push_token_persists_after_logout", False)
        flag_b = item.get("token_tied_to_previous_account_identity", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Push token for '{name}' persists after logout and stays tied to the previous account identity.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Push token for '{name}' persists after logout.",
            })
    return findings
