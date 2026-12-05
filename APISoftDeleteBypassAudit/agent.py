"""Flags API endpoints that allow a hard/permanent delete request to bypass the soft-delete flag, destroying records that should only be marked inactive."""
from typing import Any


def audit(endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if endpoint.get("uses_soft_delete") and endpoint.get("allows_hard_delete_override"):
        findings.append({"severity": "high", "issue": "Endpoint allows a hard-delete override that bypasses the soft-delete flag."})
    return findings
