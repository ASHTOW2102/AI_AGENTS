"""Flags mobile apps using biometric authentication that fall back to a weak short PIN, since the fallback becomes the real security level an attacker targets."""
from typing import Any


def audit(app: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if app.get("uses_biometric_auth") and app.get("fallback_to_weak_pin"):
        findings.append({"severity": "medium", "issue": "Biometric auth falls back to a weak PIN, which becomes the real attacked security level."})
    return findings
