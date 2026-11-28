"""Flags endpoints that do not strictly validate JSON field types, letting a string-expected field accept an array or object and confuse downstream logic."""
from typing import Any


def audit(endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not endpoint.get("validates_field_types_strictly"):
        findings.append({"severity": "medium", "issue": "Endpoint does not strictly validate JSON field types."})
    return findings
