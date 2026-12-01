"""Flags search indexes whose largest shard is more than double the size of its smallest, concentrating query load and risking uneven node pressure."""
from typing import Any


def audit(index: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    shard_sizes = index.get("shard_sizes_bytes", [])
    if shard_sizes and max(shard_sizes) > 2 * min(shard_sizes):
        findings.append({"severity": "medium", "issue": f"Shard sizes are imbalanced: largest {max(shard_sizes)} vs smallest {min(shard_sizes)}."})
    return findings
