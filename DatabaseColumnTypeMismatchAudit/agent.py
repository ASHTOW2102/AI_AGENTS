"""Flags foreign key columns whose data type does not match the referenced primary key's data type, causing implicit casts that silently defeat index usage on joins."""
from typing import Any


def audit(foreign_key: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if foreign_key.get("column_type") != foreign_key.get("referenced_column_type"):
        findings.append({"severity": "medium", "issue": "Foreign key column type does not match the referenced primary key type, risking implicit casts that defeat index usage."})
    return findings
