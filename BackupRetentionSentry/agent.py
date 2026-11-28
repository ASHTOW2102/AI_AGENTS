"""Flags backups retained longer than the organization's own legal maximum retention period, itself a compliance liability."""
from typing import Any


def audit(backup: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    retention = backup.get("retention_days", 0)
    legal_max = backup.get("legal_max_retention_days", 0)
    if legal_max and retention > legal_max:
        findings.append({"severity": "medium", "issue": f"Backup retention ({retention} days) exceeds the legal maximum ({legal_max} days)."})
    return findings
