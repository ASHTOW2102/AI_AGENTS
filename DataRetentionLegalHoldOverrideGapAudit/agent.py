"""Flags records under legal hold that remain eligible for automatic retention-policy deletion."""

from typing import Any


def audit(records: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for record in records:
        name = record.get("record_id", "unknown")
        under_legal_hold = record.get("under_legal_hold", False)
        retention_policy_marks_deletable = record.get("retention_policy_marks_deletable", False)
        hold_registered_in_deletion_system = record.get("hold_registered_in_deletion_system", False)
        days_until_scheduled_deletion = record.get("days_until_scheduled_deletion", 999)

        if not under_legal_hold:
            continue

        if retention_policy_marks_deletable and not hold_registered_in_deletion_system:
            findings.append({
                "severity": "high",
                "issue": (
                    f"Record {name} is under legal hold but the hold isn't registered in the "
                    "deletion system, and the retention policy already marks it deletable."
                ),
            })
        elif retention_policy_marks_deletable and days_until_scheduled_deletion <= 7:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"Record {name} is under legal hold and scheduled for deletion in "
                    f"{days_until_scheduled_deletion} days despite the hold being registered."
                ),
            })
        elif retention_policy_marks_deletable:
            findings.append({
                "severity": "low",
                "issue": (
                    f"Record {name} is under legal hold and marked deletable by retention "
                    "policy, worth a manual confirmation the hold will be honored."
                ),
            })
    return findings
