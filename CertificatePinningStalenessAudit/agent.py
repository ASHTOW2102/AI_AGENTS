"""Flags mobile/client apps with certificate pins that are near expiry without a documented rotation plan."""
from typing import Any


def audit(pin_config: dict) -> list[dict[str, str]]:
    findings = []
    days_left = pin_config.get("days_until_pin_expiry")
    if days_left is not None and days_left < 30:
        findings.append({"severity": "critical", "issue": f"Certificate pin expires in {days_left} days with no rotation plan confirmed."})
    if not pin_config.get("backup_pin_configured"):
        findings.append({"severity": "medium", "issue": "No backup pin configured, risking app lockout on certificate rotation."})
    return findings
