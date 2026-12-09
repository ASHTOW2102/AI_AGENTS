"""Flags database read replicas whose replication lag exceeds acceptable staleness for read workloads."""
from typing import Any


def audit(replica: dict) -> list[dict[str, str]]:
    findings = []
    lag_ms = replica.get("replication_lag_ms", 0)
    max_lag = replica.get("max_acceptable_lag_ms")
    if max_lag and lag_ms > max_lag:
        findings.append({"severity": "high", "issue": f"Replication lag {lag_ms}ms exceeds acceptable {max_lag}ms."})
    if replica.get("serves_reads") and not replica.get("lag_monitoring_enabled"):
        findings.append({"severity": "medium", "issue": "Replica serves reads but has no replication lag monitoring enabled."})
    return findings
