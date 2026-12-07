"""Flags dynamically-issued database/cloud credentials with a TTL longer than the configured maximum recommended lifetime, increasing the exposure window if the credential leaks."""
from typing import Any


def audit(credential: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    ttl_seconds = credential.get("ttl_seconds", 0)
    max_recommended_ttl = credential.get("max_recommended_ttl_seconds")
    if max_recommended_ttl and ttl_seconds > max_recommended_ttl:
        findings.append({"severity": "medium", "issue": f"Dynamic credential TTL ({ttl_seconds}s) exceeds the recommended maximum ({max_recommended_ttl}s)."})
    return findings
