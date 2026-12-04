"""Flags foreign key columns with no supporting index, causing slow joins and full table scans on cascading deletes."""
from typing import Any


def audit(foreign_key: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not foreign_key.get("has_index"):
        findings.append({"severity": "medium", "issue": "Foreign key column has no supporting index, slowing joins and cascading deletes."})
    return findings
