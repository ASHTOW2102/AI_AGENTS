"""Audit API client retry logic for missing jitter across a fleet."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("retry_without_jitter", False)
        flag_b = item.get("fixed_retry_interval_shared_across_fleet", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Client '{name}' retries without jitter using a fixed interval shared across the fleet.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Client '{name}' retries without jitter.",
            })
    return findings
