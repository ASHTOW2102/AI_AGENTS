"""Flags motion plans whose planned clearance to the nearest obstacle is below the minimum margin required for safe execution."""
from typing import Any


def audit(planner: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    clearance = planner.get("planned_clearance_m", 0)
    min_required = planner.get("min_required_clearance_m", 0)
    if min_required and clearance < min_required:
        findings.append({"severity": "high", "issue": f"Planned clearance ({clearance}m) is below the minimum required margin ({min_required}m)."})
    return findings
