"""Audit batch job scheduler configuration for jobs that can run more concurrent instances than the downstream resource can handle."""
from typing import Any


def audit(jobs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for job in jobs:
        name = job.get("name", "<unknown>")
        max_concurrent_instances = job.get("max_concurrent_instances", 1)
        downstream_connection_limit = job.get("downstream_connection_limit", 9999)
        connections_per_instance = job.get("connections_per_instance", 1)

        projected = max_concurrent_instances * connections_per_instance
        if projected > downstream_connection_limit * 1.5:
            findings.append({
                "severity": "high",
                "issue": f"Job '{name}' can open {projected} downstream connections at max concurrency, far exceeding the limit of {downstream_connection_limit}.",
            })
        elif projected > downstream_connection_limit:
            findings.append({
                "severity": "medium",
                "issue": f"Job '{name}' can open {projected} downstream connections at max concurrency, exceeding the limit of {downstream_connection_limit}.",
            })
    return findings
