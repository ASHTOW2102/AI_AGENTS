"""Audit list-returning endpoints for missing pagination."""
from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for endpoint in endpoints:
        name = endpoint.get("name", "<unknown>")
        supports_pagination = endpoint.get("supports_pagination", False)
        table_row_estimate = endpoint.get("table_row_estimate", 0)

        if not supports_pagination and table_row_estimate >= 100000:
            findings.append({
                "severity": "high",
                "issue": f"Endpoint '{name}' returns an unbounded list against a table of ~{table_row_estimate} rows.",
            })
        elif not supports_pagination and table_row_estimate >= 1000:
            findings.append({
                "severity": "medium",
                "issue": f"Endpoint '{name}' returns an unbounded list against a growing table.",
            })
    return findings
