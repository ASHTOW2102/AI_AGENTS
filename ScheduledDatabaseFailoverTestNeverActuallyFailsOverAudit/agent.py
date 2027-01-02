"""Audit scheduled database failover tests that never perform a real failover."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("test_validates_config_only", False)
        flag_b = item.get("never_triggers_real_failover", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Failover test '{name}' validates config only and never triggers a real failover.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Failover test '{name}' validates config only.",
            })
    return findings
