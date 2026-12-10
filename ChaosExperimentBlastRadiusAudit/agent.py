"""Flags chaos engineering experiments configured without a bounded blast radius or abort conditions."""
from typing import Any


def audit(experiment: dict) -> list[dict[str, str]]:
    findings = []
    if not experiment.get("target_percentage") or experiment.get("target_percentage", 0) > 50:
        findings.append({"severity": "high", "issue": "Experiment targets more than half of instances or has no bounded target percentage."})
    if not experiment.get("abort_conditions"):
        findings.append({"severity": "medium", "issue": "No automatic abort conditions configured for the experiment."})
    return findings
