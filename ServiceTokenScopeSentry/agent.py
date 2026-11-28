"""Flags internal service-to-service tokens with no audience restriction, letting a token issued for one service be replayed against any other service that trusts the same issuer."""
from typing import Any


def audit(service_token: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not service_token.get("has_audience_restriction"):
        findings.append({"severity": "high", "issue": "Service token has no audience restriction and can be replayed against other services."})
    return findings
