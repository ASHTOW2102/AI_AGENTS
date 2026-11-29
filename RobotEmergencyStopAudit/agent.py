"""Flags robots with no hardware emergency stop, or whose e-stop response time exceeds the safety-rated maximum."""
from typing import Any


def audit(robot: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not robot.get("has_hardware_estop"):
        findings.append({"severity": "high", "issue": "Robot has no hardware emergency stop."})
    else:
        response_time = robot.get("estop_response_time_ms", 0)
        max_allowed = robot.get("max_allowed_response_ms", 0)
        if max_allowed and response_time > max_allowed:
            findings.append({"severity": "high", "issue": f"E-stop response time ({response_time}ms) exceeds the safety-rated maximum ({max_allowed}ms)."})
    return findings
