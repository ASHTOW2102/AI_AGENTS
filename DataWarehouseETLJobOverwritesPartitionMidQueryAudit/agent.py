"""Audit ETL jobs that overwrite a warehouse partition while queries may be reading it."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("overwrites_partition_in_place", False)
        flag_b = item.get("no_query_isolation_during_load", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"ETL job '{name}' overwrites a partition in place with no query isolation during load.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"ETL job '{name}' overwrites a partition in place.",
            })
    return findings
