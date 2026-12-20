"""Audit replica read routing against the caller's consistency needs."""
from typing import Any


def audit(reads: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for read in reads:
        name = read.get("name", "<unknown>")
        replica_lag_ms = read.get("replica_lag_ms", 0)
        max_staleness_tolerated_ms = read.get("max_staleness_tolerated_ms")

        if max_staleness_tolerated_ms is None:
            continue

        if replica_lag_ms > max_staleness_tolerated_ms * 2:
            findings.append({
                "severity": "high",
                "issue": f"Read '{name}' tolerates {max_staleness_tolerated_ms}ms staleness but replica lag is {replica_lag_ms}ms.",
            })
        elif replica_lag_ms > max_staleness_tolerated_ms:
            findings.append({
                "severity": "medium",
                "issue": f"Read '{name}' exceeds its tolerated staleness window.",
            })
    return findings
