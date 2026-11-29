"""Flags lidar configurations whose occluded field-of-view percentage exceeds the perception stack's own acceptable blind-spot budget."""
from typing import Any


def audit(lidar: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    occluded = lidar.get("occluded_fov_percentage", 0)
    max_acceptable = lidar.get("max_acceptable_occlusion_percentage", 0)
    if max_acceptable and occluded > max_acceptable:
        findings.append({"severity": "high", "issue": f"Occluded field of view ({occluded}%) exceeds the acceptable blind-spot budget ({max_acceptable}%)."})
    return findings
