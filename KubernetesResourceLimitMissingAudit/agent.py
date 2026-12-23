"""Audit Kubernetes workload specs for missing CPU/memory resource limits."""
from typing import Any


def audit(workloads: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for wl in workloads:
        name = wl.get("name", "<unknown>")
        has_memory_limit = wl.get("has_memory_limit", False)
        has_cpu_limit = wl.get("has_cpu_limit", False)
        is_production = wl.get("is_production", False)

        if is_production and not has_memory_limit:
            findings.append({
                "severity": "high",
                "issue": f"Production workload '{name}' has no memory limit set, risking node-level OOM eviction storms.",
            })
        elif is_production and not has_cpu_limit:
            findings.append({
                "severity": "medium",
                "issue": f"Production workload '{name}' has no CPU limit set, risking noisy-neighbor throttling.",
            })
    return findings
