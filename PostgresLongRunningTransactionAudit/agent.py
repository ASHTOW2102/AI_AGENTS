"""Flags PostgreSQL transactions open for longer than safe thresholds, which block vacuum and hold locks."""
from typing import Any


def audit(transaction: dict) -> list[dict[str, str]]:
    findings = []
    duration = transaction.get("duration_seconds", 0)
    threshold = transaction.get("max_duration_seconds")
    if threshold and duration > threshold:
        findings.append({"severity": "high", "issue": f"Transaction open for {duration}s exceeds threshold {threshold}s, blocking autovacuum."})
    if transaction.get("holds_exclusive_lock") and duration > 30:
        findings.append({"severity": "critical", "issue": "Long-running transaction holds an exclusive lock."})
    return findings
