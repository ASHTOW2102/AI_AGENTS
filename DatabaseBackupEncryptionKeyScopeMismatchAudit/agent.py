"""Flags database backups encrypted with a key whose access policy is broader than the live database's."""

from typing import Any


def audit(backups: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for backup in backups:
        name = backup.get("backup_name", "unknown")
        backup_key_principal_count = backup.get("backup_encryption_key_principal_count", 0)
        live_db_principal_count = backup.get("live_database_access_principal_count", 0)
        contains_sensitive_data = backup.get("contains_sensitive_data", False)

        if backup_key_principal_count <= live_db_principal_count:
            continue

        extra_principals = backup_key_principal_count - live_db_principal_count

        if contains_sensitive_data and extra_principals >= 5:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name}'s encryption key is accessible to {extra_principals} more "
                    "principals than the live database itself, undermining the backup's "
                    "encryption for sensitive data."
                ),
            })
        elif contains_sensitive_data:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name}'s encryption key is accessible to {extra_principals} more "
                    "principals than the live database."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name}'s encryption key is accessible to {extra_principals} more "
                    "principals than the live database."
                ),
            })
    return findings
