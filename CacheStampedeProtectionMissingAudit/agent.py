"""Audit cache entries for missing stampede protection."""
from typing import Any


def audit(cache_entries: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for entry in cache_entries:
        key = entry.get("key", "<unknown>")
        concurrent_readers = entry.get("concurrent_readers", 0)
        has_stampede_protection = entry.get("has_stampede_protection", False)
        regeneration_cost_ms = entry.get("regeneration_cost_ms", 0)

        if not has_stampede_protection and concurrent_readers >= 50 and regeneration_cost_ms >= 200:
            findings.append({
                "severity": "high",
                "issue": f"Cache key '{key}' has {concurrent_readers} concurrent readers and no stampede protection.",
            })
        elif not has_stampede_protection and concurrent_readers >= 20:
            findings.append({
                "severity": "medium",
                "issue": f"Cache key '{key}' has no stampede protection under moderate concurrency.",
            })
    return findings
