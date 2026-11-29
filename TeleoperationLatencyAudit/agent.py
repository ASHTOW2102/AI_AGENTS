"""Flags teleoperated robots whose round-trip control latency exceeds the safe bound with no predictive display to compensate the operator's perception of delay."""
from typing import Any


def audit(teleop: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    latency = teleop.get("round_trip_latency_ms", 0)
    max_safe = teleop.get("max_safe_latency_ms", 0)
    if max_safe and latency > max_safe and not teleop.get("has_predictive_display"):
        findings.append({"severity": "high", "issue": f"Round-trip latency ({latency}ms) exceeds the safe bound ({max_safe}ms) with no predictive display."})
    return findings
