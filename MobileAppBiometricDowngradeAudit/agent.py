"""Flags mobile apps whose biometric authentication silently falls back to a weaker method (PIN, no auth) without informing the user that protection has been downgraded."""
from typing import Any


def audit(auth_flow: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if auth_flow.get("biometric_fallback_enabled") and not auth_flow.get("notifies_user_on_downgrade"):
        findings.append({"severity": "medium", "issue": "Biometric auth falls back to a weaker method without notifying the user of the downgrade."})
    return findings
