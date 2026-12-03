"""Flags single-page apps that enforce route authorization only in client-side routing logic without also enforcing it on the underlying API calls."""
from typing import Any


def audit(spa: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if spa.get("enforces_route_auth_client_side_only") and not spa.get("enforces_auth_on_api_calls"):
        findings.append({"severity": "high", "issue": "Route authorization is enforced client-side only, with no enforcement on the underlying API calls."})
    return findings
