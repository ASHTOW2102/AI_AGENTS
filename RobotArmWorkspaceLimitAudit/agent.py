"""Flags robot arms with no software-enforced joint limit stop, relying on hardware hard stops alone to prevent self-collision or workspace violations."""
from typing import Any


def audit(arm: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not arm.get("enforces_joint_limit_software_stop"):
        findings.append({"severity": "medium", "issue": "Arm has no software-enforced joint limit stop."})
    return findings
