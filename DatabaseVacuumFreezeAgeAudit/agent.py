"""Flags tables whose oldest unfrozen transaction age has exceeded the configured threshold relative to the wraparound limit, risking an emergency autovacuum or outage."""
from typing import Any


def audit(table: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    freeze_age = table.get("transaction_freeze_age", 0)
    wraparound_limit = table.get("wraparound_limit")
    warning_ratio = table.get("warning_ratio", 0.8)
    if wraparound_limit and freeze_age > wraparound_limit * warning_ratio:
        findings.append({"severity": "high", "issue": "Table's transaction freeze age is approaching the wraparound limit."})
    return findings
