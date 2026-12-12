"""Flags log aggregation pipelines whose ingestion lag exceeds the threshold needed for timely alerting."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("lag_seconds", 0)
    limit = resource.get("max_acceptable_lag_seconds")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Log pipeline lag of {value} exceeds the configured limit of {limit}."})
    return findings
