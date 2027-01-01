"""Audit feature flag kill switches that have never been exercised since creation."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("kill_switch_never_tested", False)
        flag_b = item.get("guards_critical_path", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Kill switch for flag '{name}' has never been tested and guards a critical path.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Kill switch for flag '{name}' has never been tested.",
            })
    return findings
