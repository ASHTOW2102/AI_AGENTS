"""Flags grippers commanded to exceed the safe force limit while handling fragile objects, risking crushing the payload."""
from typing import Any


def audit(gripper: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    commanded = gripper.get("commanded_force_n", 0)
    max_safe = gripper.get("max_safe_force_n", 0)
    if gripper.get("handles_fragile_objects") and max_safe and commanded > max_safe:
        findings.append({"severity": "high", "issue": f"Commanded gripper force ({commanded}N) exceeds the safe limit ({max_safe}N) for fragile objects."})
    return findings
