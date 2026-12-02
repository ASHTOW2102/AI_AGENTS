"""Flags destructive database migrations shipped with no rollback script, leaving no safe path back if the migration causes a production incident."""
from typing import Any


def audit(migration: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if migration.get("is_destructive") and not migration.get("has_rollback_script"):
        findings.append({"severity": "high", "issue": "Destructive migration has no rollback script."})
    return findings
