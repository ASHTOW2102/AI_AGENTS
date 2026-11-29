"""Flags robots whose total peak power draw across all subsystems exceeds the power supply's rated output."""
from typing import Any


def audit(robot: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    peak_draw = robot.get("total_peak_draw_w", 0)
    rated = robot.get("power_supply_rated_w", 0)
    if rated and peak_draw > rated:
        findings.append({"severity": "high", "issue": f"Total peak power draw ({peak_draw}W) exceeds the power supply's rated output ({rated}W)."})
    return findings
