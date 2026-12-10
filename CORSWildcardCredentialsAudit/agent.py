"""Flags CORS configurations combining a wildcard origin with credentialed requests, which browsers forbid and often paper over with origin reflection."""
from typing import Any


def audit(cors_config: dict) -> list[dict[str, str]]:
    findings = []
    if cors_config.get("allow_origin") == "*" and cors_config.get("allow_credentials"):
        findings.append({"severity": "critical", "issue": "Wildcard origin combined with allow_credentials; likely reflecting Origin unsafely."})
    if cors_config.get("reflects_origin") and not cors_config.get("origin_allowlist"):
        findings.append({"severity": "high", "issue": "Origin is reflected back without validation against an allowlist."})
    return findings
