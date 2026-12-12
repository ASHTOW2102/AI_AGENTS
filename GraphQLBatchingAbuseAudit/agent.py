"""Flags GraphQL requests batching more queries per call than the configured abuse threshold."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("batched_query_count", 0)
    limit = resource.get("max_batched_queries_per_request")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Batched query count of {value} exceeds the configured limit of {limit}."})
    return findings
