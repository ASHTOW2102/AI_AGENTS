"""Flags dynamic secrets vault leases that have exceeded their TTL without being renewed, leaving stale credentials that should have been revoked."""
from typing import Any


def audit(lease: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    age_seconds = lease.get("age_seconds", 0)
    ttl_seconds = lease.get("ttl_seconds")
    if ttl_seconds and age_seconds > ttl_seconds and not lease.get("renewed"):
        findings.append({"severity": "high", "issue": "Vault lease has exceeded its TTL without renewal and should have been revoked."})
    return findings
