"""Flags tables whose dead tuple percentage has already exceeded the configured autovacuum threshold, meaning vacuuming is not keeping pace with write/delete churn."""
from typing import Any


def audit(table: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    dead_tuples = table.get("dead_tuple_percentage", 0)
    threshold = table.get("autovacuum_threshold_percentage", 0)
    if threshold and dead_tuples > threshold:
        findings.append({"severity": "medium", "issue": f"Dead tuple percentage ({dead_tuples}%) exceeds the autovacuum threshold ({threshold}%)."})
    return findings
