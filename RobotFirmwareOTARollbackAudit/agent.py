"""Flags robot firmware update mechanisms with no automatic rollback on a failed over-the-air update, risking a bricked or unsafe robot in the field."""
from typing import Any


def audit(firmware: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not firmware.get("supports_rollback_on_failed_update"):
        findings.append({"severity": "high", "issue": "Firmware OTA mechanism has no automatic rollback on a failed update."})
    return findings
