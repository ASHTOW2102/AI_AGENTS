"""Audit database replica failover configurations for whether a failover has ever actually been exercised."""
from typing import Any


def audit(clusters: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for cluster in clusters:
        name = cluster.get("name", "<unknown>")
        automatic_failover_enabled = cluster.get("automatic_failover_enabled", False)
        days_since_last_failover_test = cluster.get("days_since_last_failover_test", 9999)
        is_production = cluster.get("is_production", False)

        if is_production and automatic_failover_enabled and days_since_last_failover_test > 180:
            findings.append({
                "severity": "high",
                "issue": f"Production cluster '{name}' has automatic failover enabled but it has not been tested in {days_since_last_failover_test}d.",
            })
        elif is_production and not automatic_failover_enabled:
            findings.append({
                "severity": "medium",
                "issue": f"Production cluster '{name}' has no automatic failover configured.",
            })
    return findings
