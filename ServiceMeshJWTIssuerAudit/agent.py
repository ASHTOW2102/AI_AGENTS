"""Flags service mesh JWT authentication policies that accept tokens from an issuer not on the configured trusted-issuer allowlist."""
from typing import Any


def audit(jwt_policy: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    issuer = jwt_policy.get("token_issuer")
    trusted_issuers = jwt_policy.get("trusted_issuers", [])
    if issuer and trusted_issuers and issuer not in trusted_issuers:
        findings.append({"severity": "high", "issue": f"Token issuer '{issuer}' is not on the trusted-issuer allowlist."})
    return findings
