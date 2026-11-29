"""Flags robot sensors that have gone uncalibrated past their own configured maximum calibration interval."""
from typing import Any


def audit(sensor: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    days_since = sensor.get("days_since_last_calibration", 0)
    max_interval = sensor.get("max_calibration_interval_days", 0)
    if max_interval and days_since > max_interval:
        findings.append({"severity": "medium", "issue": f"Sensor was last calibrated {days_since} days ago, past its {max_interval}-day interval."})
    return findings
