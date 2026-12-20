"""Audit search indexes for staleness against their freshness SLA."""
from typing import Any


def audit(indexes: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for index in indexes:
        name = index.get("name", "<unknown>")
        hours_since_reindex = index.get("hours_since_reindex", 0)
        freshness_sla_hours = index.get("freshness_sla_hours")

        if not freshness_sla_hours:
            continue

        if hours_since_reindex > freshness_sla_hours * 2:
            findings.append({
                "severity": "high",
                "issue": f"Index '{name}' is {hours_since_reindex}h stale against a {freshness_sla_hours}h SLA.",
            })
        elif hours_since_reindex > freshness_sla_hours:
            findings.append({
                "severity": "medium",
                "issue": f"Index '{name}' has missed its {freshness_sla_hours}h freshness SLA.",
            })
    return findings
