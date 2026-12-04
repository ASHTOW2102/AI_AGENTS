"""Flags database indexes whose fragmentation percentage exceeds the configured rebuild threshold, degrading lookup performance."""
from typing import Any


def audit(index: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    fragmentation = index.get("fragmentation_percentage", 0)
    threshold = index.get("rebuild_threshold_percentage")
    if threshold and fragmentation > threshold:
        findings.append({"severity": "low", "issue": f"Index fragmentation ({fragmentation}%) exceeds the rebuild threshold ({threshold}%)."})
    return findings
