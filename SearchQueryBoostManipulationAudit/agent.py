"""Flags search ranking configurations that let a user-supplied boost parameter apply to any field, allowing a crafted query to force irrelevant content to the top of results."""
from typing import Any


def audit(search_config: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if search_config.get("accepts_user_supplied_boost") and not search_config.get("boost_field_allowlisted"):
        findings.append({"severity": "medium", "issue": "User-supplied boost parameter is not restricted to an allowlisted field, enabling ranking manipulation."})
    return findings
