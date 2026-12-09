"""Flags Redis instances using an eviction policy mismatched with their workload type (cache vs. persistent store)."""
from typing import Any


def audit(instance: dict) -> list[dict[str, str]]:
    findings = []
    policy = instance.get("maxmemory_policy", "noeviction")
    workload = instance.get("workload_type")
    if workload == "cache" and policy == "noeviction":
        findings.append({"severity": "medium", "issue": "Cache workload uses 'noeviction' policy, risking write errors when memory is full."})
    if workload == "persistent" and policy != "noeviction":
        findings.append({"severity": "high", "issue": f"Persistent workload uses eviction policy '{policy}', risking silent data loss."})
    return findings
