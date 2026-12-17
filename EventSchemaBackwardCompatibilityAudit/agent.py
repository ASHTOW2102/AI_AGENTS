"""Audit event schema changes for backward-compatibility breaks."""
from typing import Any


def audit(schema_changes: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for change in schema_changes:
        event_name = change.get("event_name", "<unknown>")
        change_type = change.get("change_type", "")
        field_name = change.get("field_name", "<unknown>")
        active_consumer_count = change.get("active_consumer_count", 0)

        if change_type in {"remove_field", "change_field_type"} and active_consumer_count > 0:
            severity = "high" if active_consumer_count >= 3 else "medium"
            findings.append({
                "severity": severity,
                "issue": f"Event '{event_name}' {change_type} on '{field_name}' affects {active_consumer_count} active consumer(s).",
            })
    return findings
