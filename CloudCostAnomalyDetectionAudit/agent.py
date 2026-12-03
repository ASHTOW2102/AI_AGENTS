"""Flags cloud accounts with no cost anomaly detection configured, so a runaway resource or abuse incident is caught only when the bill arrives."""
from typing import Any


def audit(billing: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not billing.get("has_anomaly_detection"):
        findings.append({"severity": "medium", "issue": "No cost anomaly detection is configured on this account."})
    return findings
