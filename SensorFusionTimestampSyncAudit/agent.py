"""Flags sensor fusion pipelines whose maximum observed timestamp skew between sensors exceeds the fusion algorithm's own tolerance, risking misregistered measurements."""
from typing import Any


def audit(fusion: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    skew = fusion.get("max_sensor_timestamp_skew_ms", 0)
    max_allowed = fusion.get("max_allowed_skew_ms", 0)
    if max_allowed and skew > max_allowed:
        findings.append({"severity": "high", "issue": f"Sensor timestamp skew ({skew}ms) exceeds the fusion tolerance ({max_allowed}ms)."})
    return findings
