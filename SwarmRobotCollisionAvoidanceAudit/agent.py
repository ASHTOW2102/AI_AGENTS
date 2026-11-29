"""Flags robot swarms with no inter-robot collision avoidance enabled, risking agents colliding with each other rather than just with the environment."""
from typing import Any


def audit(swarm: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not swarm.get("inter_robot_collision_avoidance_enabled"):
        findings.append({"severity": "high", "issue": "Swarm has no inter-robot collision avoidance enabled."})
    return findings
