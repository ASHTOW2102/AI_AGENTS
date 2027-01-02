"""Audit API throttling limits enforced per instance rather than globally."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("limit_enforced_per_instance", False)
        flag_b = item.get("traffic_balanced_across_many_instances", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Throttle for '{name}' is enforced per instance and traffic is balanced across many instances.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Throttle for '{name}' is enforced per instance.",
            })
    return findings
