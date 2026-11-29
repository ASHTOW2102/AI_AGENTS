"""Flags robot joints commanded to exceed their own rated maximum torque, risking gearbox damage or a runaway motion."""
from typing import Any


def audit(joint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    commanded = joint.get("commanded_torque_nm", 0)
    max_rated = joint.get("max_rated_torque_nm", 0)
    if max_rated and commanded > max_rated:
        findings.append({"severity": "high", "issue": f"Commanded torque ({commanded} Nm) exceeds the joint's rated maximum ({max_rated} Nm)."})
    return findings
