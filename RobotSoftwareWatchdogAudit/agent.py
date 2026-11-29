"""Flags robot control software with no watchdog timer, so a hung process leaves actuators holding their last command instead of entering a safe state."""
from typing import Any


def audit(software: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not software.get("watchdog_enabled"):
        findings.append({"severity": "high", "issue": "Control software has no watchdog timer; a hang leaves actuators holding their last command."})
    return findings
