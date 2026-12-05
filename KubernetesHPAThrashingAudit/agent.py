"""Flags Horizontal Pod Autoscalers with no stabilization window configured, causing rapid scale-up/scale-down thrashing in response to transient load spikes."""
from typing import Any


def audit(hpa: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not hpa.get("stabilization_window_seconds"):
        findings.append({"severity": "medium", "issue": "HPA has no stabilization window configured, risking scale thrashing on transient spikes."})
    return findings
