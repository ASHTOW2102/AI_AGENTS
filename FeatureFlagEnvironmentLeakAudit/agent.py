"""Flags feature flags intended for a non-production environment that are nonetheless enabled in production."""
from typing import Any


def audit(flag: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if flag.get("intended_for_environment") != "production" and flag.get("enabled_in_production"):
        findings.append({"severity": "high", "issue": f"Flag intended for '{flag.get('intended_for_environment')}' is enabled in production."})
    return findings
