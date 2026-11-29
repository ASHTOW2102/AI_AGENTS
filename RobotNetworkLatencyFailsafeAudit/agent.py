"""Flags remotely controlled robots with no failsafe behavior on control-link loss, or whose link latency exceeds the acceptable bound despite having one."""
from typing import Any


def audit(robot: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not robot.get("has_failsafe_on_link_loss"):
        findings.append({"severity": "high", "issue": "Robot has no failsafe behavior configured for control-link loss."})
    else:
        latency = robot.get("control_link_latency_ms", 0)
        max_acceptable = robot.get("max_acceptable_latency_ms", 0)
        if max_acceptable and latency > max_acceptable:
            findings.append({"severity": "medium", "issue": f"Control link latency ({latency}ms) exceeds the acceptable bound ({max_acceptable}ms)."})
    return findings
