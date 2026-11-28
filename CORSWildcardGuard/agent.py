"""Flags CORS policies that combine a wildcard Access-Control-Allow-Origin with Allow-Credentials, letting any site read authenticated responses."""
from typing import Any


def audit(cors_policy: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if cors_policy.get("allow_origin") == "*" and cors_policy.get("allow_credentials"):
        findings.append({"severity": "high", "issue": "CORS policy allows credentials with a wildcard origin, letting any site read authenticated responses."})
    return findings
