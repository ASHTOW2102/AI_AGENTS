"""Flags APIs that trust an internal auth-bypass header without that header being stripped at the public edge, letting an external client set it directly."""
from typing import Any


def audit(endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if endpoint.get("trusts_internal_auth_bypass_header") and not endpoint.get("header_is_stripped_at_edge"):
        findings.append({"severity": "high", "issue": "Internal auth-bypass header is trusted but not stripped at the public edge."})
    return findings
