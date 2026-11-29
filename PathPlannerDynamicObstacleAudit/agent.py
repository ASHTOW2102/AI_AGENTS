"""Flags path planners that do not replan when a dynamic obstacle appears, instead continuing to execute a path computed against a stale obstacle map."""
from typing import Any


def audit(planner: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not planner.get("replans_on_dynamic_obstacle"):
        findings.append({"severity": "high", "issue": "Planner does not replan when a dynamic obstacle appears."})
    return findings
