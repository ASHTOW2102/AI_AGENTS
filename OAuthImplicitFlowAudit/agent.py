"""Flags OAuth clients still using the deprecated implicit flow, which returns access tokens directly in the URL fragment with no way to verify the recipient."""
from typing import Any


def audit(client: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if client.get("uses_implicit_flow"):
        findings.append({"severity": "high", "issue": "Client uses the deprecated OAuth implicit flow."})
    return findings
