"""Flags autoscaler configurations with scale-in/scale-out cooldowns too short, causing thrashing under fluctuating load."""
from typing import Any


def audit(autoscaler: dict) -> list[dict[str, str]]:
    findings = []
    scale_out = autoscaler.get("scale_out_cooldown_seconds", 300)
    scale_in = autoscaler.get("scale_in_cooldown_seconds", 300)
    if scale_out < 60:
        findings.append({"severity": "medium", "issue": f"Scale-out cooldown of {scale_out}s is short enough to cause thrashing."})
    if scale_in < scale_out:
        findings.append({"severity": "low", "issue": "Scale-in cooldown is shorter than scale-out cooldown, risking premature downscale."})
    return findings
