"""Audit redirect endpoints for open-redirect exposure."""
from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for endpoint in endpoints:
        name = endpoint.get("name", "<unknown>")
        destination_from_user_input = endpoint.get("destination_from_user_input", False)
        validates_against_allowlist = endpoint.get("validates_against_allowlist", False)
        is_used_in_auth_flow = endpoint.get("is_used_in_auth_flow", False)

        if destination_from_user_input and not validates_against_allowlist and is_used_in_auth_flow:
            findings.append({
                "severity": "high",
                "issue": f"Auth-flow redirect '{name}' accepts an unvalidated destination URL.",
            })
        elif destination_from_user_input and not validates_against_allowlist:
            findings.append({
                "severity": "medium",
                "issue": f"Redirect '{name}' accepts an unvalidated destination URL.",
            })
    return findings
