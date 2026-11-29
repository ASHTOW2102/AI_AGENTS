"""Flags SLAM pipelines whose accumulated pose drift exceeds the application's own maximum acceptable drift before a loop closure corrects it."""
from typing import Any


def audit(slam: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    drift = slam.get("accumulated_drift_m", 0)
    max_acceptable = slam.get("max_acceptable_drift_m", 0)
    if max_acceptable and drift > max_acceptable:
        findings.append({"severity": "high", "issue": f"Accumulated SLAM drift ({drift}m) exceeds the max acceptable drift ({max_acceptable}m)."})
    return findings
