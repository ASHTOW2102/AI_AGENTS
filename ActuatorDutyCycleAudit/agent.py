"""Flags actuators run at a duty cycle above their rated maximum, risking winding overheating and premature failure."""
from typing import Any


def audit(actuator: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    duty_cycle = actuator.get("duty_cycle_percentage", 0)
    max_rated = actuator.get("max_rated_duty_cycle_percentage", 0)
    if max_rated and duty_cycle > max_rated:
        findings.append({"severity": "medium", "issue": f"Duty cycle ({duty_cycle}%) exceeds the actuator's rated maximum ({max_rated}%)."})
    return findings
