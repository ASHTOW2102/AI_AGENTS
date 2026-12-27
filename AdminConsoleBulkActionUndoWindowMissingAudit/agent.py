"""Flags irreversible admin console bulk actions with no undo or confirmation delay window."""

from typing import Any


def audit(bulk_actions: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for action in bulk_actions:
        name = action.get("action_name", "unknown")
        is_destructive = action.get("is_destructive", False)
        has_undo_window = action.get("has_undo_window", False)
        requires_typed_confirmation = action.get("requires_typed_confirmation", False)
        max_affected_records = action.get("max_affected_records_per_run", 0)

        if has_undo_window:
            continue

        if is_destructive and not requires_typed_confirmation and max_affected_records > 1000:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} can destructively affect up to {max_affected_records} records "
                    "per run with no undo window and no typed confirmation step."
                ),
            })
        elif is_destructive and max_affected_records > 100:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} can destructively affect up to {max_affected_records} records "
                    "per run with no undo window."
                ),
            })
        elif is_destructive:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} is a destructive bulk action with no undo window, though its "
                    "blast radius per run is currently small."
                ),
            })
    return findings
