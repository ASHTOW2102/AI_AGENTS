"""Flags responses whose rate-limit headers expose an internal backend/shard identifier, handing attackers free infrastructure reconnaissance."""
from typing import Any


def audit(response: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if response.get("rate_limit_headers_expose_backend_identifier"):
        findings.append({"severity": "medium", "issue": "Rate-limit headers expose an internal backend/shard identifier."})
    return findings
