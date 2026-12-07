"""Flags feature flags whose client-side fallback default value differs from the flag's configured off-state value, causing inconsistent behavior during a flag-service outage."""
from typing import Any


def audit(flag: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if flag.get("client_fallback_default") != flag.get("configured_off_value"):
        findings.append({"severity": "medium", "issue": "Client-side fallback default does not match the configured off-state value."})
    return findings
