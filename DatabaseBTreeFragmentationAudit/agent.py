"""Flags B-tree indexes whose fragmentation exceeds the threshold that degrades range scan performance."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("fragmentation_pct", 0)
    limit = resource.get("max_acceptable_fragmentation_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Index fragmentation of {value} exceeds the configured limit of {limit}."})
    return findings
