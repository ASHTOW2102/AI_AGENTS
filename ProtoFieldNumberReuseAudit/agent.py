"""Audit protobuf schema changes for reused deleted field numbers."""
from typing import Any


def audit(schema_changes: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for change in schema_changes:
        message_name = change.get("message_name", "<unknown>")
        field_number = change.get("field_number")
        was_previously_deleted = change.get("was_previously_deleted", False)
        is_reserved = change.get("is_reserved", False)

        if was_previously_deleted and not is_reserved:
            findings.append({
                "severity": "high",
                "issue": f"Message '{message_name}' reuses field number {field_number} from a deleted field instead of reserving it.",
            })
    return findings
