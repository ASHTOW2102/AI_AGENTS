"""Flags backup systems using encryption keys that have not been rotated within policy limits."""
from typing import Any


def audit(backup_system: dict) -> list[dict[str, str]]:
    findings = []
    days_since_rotation = backup_system.get("days_since_key_rotation", 0)
    max_days = backup_system.get("max_rotation_days")
    if max_days and days_since_rotation > max_days:
        findings.append({"severity": "high", "issue": f"Backup encryption key has not rotated in {days_since_rotation} days (limit {max_days})."})
    if not backup_system.get("key_rotation_automated"):
        findings.append({"severity": "low", "issue": "Key rotation is manual rather than automated, increasing risk of missed rotations."})
    return findings
