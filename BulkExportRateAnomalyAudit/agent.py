"""Audit data exports for sudden volume anomalies versus baseline."""
from typing import Any


def audit(export_events: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for event in export_events:
        account = event.get("account", "<unknown>")
        exported_records = event.get("exported_records", 0)
        baseline_avg_records = event.get("baseline_avg_records", 0)

        if baseline_avg_records <= 0:
            continue

        ratio = exported_records / baseline_avg_records
        if ratio >= 10:
            findings.append({
                "severity": "high",
                "issue": f"Account '{account}' exported {ratio:.1f}x its baseline record volume.",
            })
        elif ratio >= 3:
            findings.append({
                "severity": "medium",
                "issue": f"Account '{account}' exported {ratio:.1f}x its baseline record volume.",
            })
    return findings
