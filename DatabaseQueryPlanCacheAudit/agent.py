"""Flags databases with query plan caching disabled, forcing a full re-plan of every query execution."""
from typing import Any


def audit(db: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not db.get("plan_cache_enabled"):
        findings.append({"severity": "medium", "issue": "Query plan caching is disabled, forcing re-planning on every execution."})
    return findings
