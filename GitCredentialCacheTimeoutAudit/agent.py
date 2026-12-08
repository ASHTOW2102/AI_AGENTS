"""Flags git credential cache configurations with a timeout so long that cached plaintext credentials remain in memory far beyond a typical work session."""
from typing import Any


def audit(credential_cache: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    timeout_seconds = credential_cache.get("timeout_seconds", 0)
    max_recommended_seconds = credential_cache.get("max_recommended_seconds", 3600)
    if timeout_seconds > max_recommended_seconds:
        findings.append({"severity": "low", "issue": f"Credential cache timeout ({timeout_seconds}s) exceeds the recommended maximum ({max_recommended_seconds}s)."})
    return findings
