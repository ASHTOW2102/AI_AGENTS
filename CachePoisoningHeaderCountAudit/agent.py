"""Flags HTTP caches configured to vary on more unkeyed headers than is safe against cache poisoning."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("unkeyed_header_count", 0)
    limit = resource.get("max_safe_unkeyed_headers")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Unkeyed header count of {value} exceeds the configured limit of {limit}."})
    return findings
