"""Flags log storage configurations whose retention period falls short of compliance requirements."""
from typing import Any


def audit(log_store: dict) -> list[dict[str, str]]:
    findings = []
    retention_days = log_store.get("retention_days", 0)
    required_days = log_store.get("compliance_required_days")
    if required_days and retention_days < required_days:
        findings.append({"severity": "high", "issue": f"Retention of {retention_days} days is below the compliance requirement of {required_days} days."})
    if log_store.get("immutable") is False and log_store.get("compliance_required_days"):
        findings.append({"severity": "medium", "issue": "Logs subject to compliance retention are not stored immutably."})
    return findings
