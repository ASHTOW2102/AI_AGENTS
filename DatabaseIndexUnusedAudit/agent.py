"""Flags database indexes with zero scans over the last 30 days, dead weight that still costs write amplification and storage."""
from typing import Any


def audit(index: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if index.get("scan_count_last_30_days", 0) == 0:
        findings.append({"severity": "low", "issue": "Index has had zero scans in the last 30 days."})
    return findings
