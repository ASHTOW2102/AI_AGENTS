"""Audit bulk-delete operations for missing confirmation safeguards."""
from typing import Any


def audit(operations: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for operation in operations:
        name = operation.get("name", "<unknown>")
        requires_confirmation = operation.get("requires_confirmation", False)
        supports_dry_run = operation.get("supports_dry_run", False)
        max_affected_records = operation.get("max_affected_records", 0)

        if not requires_confirmation and not supports_dry_run and max_affected_records > 100:
            findings.append({
                "severity": "high",
                "issue": f"Operation '{name}' can delete up to {max_affected_records} records with no confirmation or dry-run.",
            })
        elif not requires_confirmation and not supports_dry_run:
            findings.append({
                "severity": "medium",
                "issue": f"Operation '{name}' has no confirmation or dry-run step.",
            })
    return findings
