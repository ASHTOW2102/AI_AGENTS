"""Audit API error response schemas for inconsistency across endpoints."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("error_schema_differs_by_endpoint", False)
        flag_b = item.get("no_shared_error_contract_documented", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"API '{name}' has inconsistent error schemas across endpoints with no documented shared contract.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"API '{name}' has inconsistent error schemas across endpoints.",
            })
    return findings
