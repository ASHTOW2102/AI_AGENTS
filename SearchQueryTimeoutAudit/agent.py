"""Flags search services with no per-query timeout, letting a single expensive query tie up resources indefinitely."""
from typing import Any


def audit(search: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not search.get("has_query_timeout"):
        findings.append({"severity": "medium", "issue": "Search service has no per-query timeout."})
    return findings
