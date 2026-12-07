"""Flags long-running queries whose row-lock count has crossed the configured threshold where the database engine escalates to a table-level lock, blocking unrelated writers."""
from typing import Any


def audit(query: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    row_locks = query.get("row_lock_count", 0)
    escalation_threshold = query.get("lock_escalation_threshold")
    if escalation_threshold and row_locks > escalation_threshold:
        findings.append({"severity": "high", "issue": f"Query holds {row_locks} row locks, exceeding the escalation threshold ({escalation_threshold}) and risking a table lock."})
    return findings
