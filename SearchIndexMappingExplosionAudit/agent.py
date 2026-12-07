"""Flags search indexes with dynamic field mapping enabled and no field count cap, risking a mapping explosion from unbounded dynamically-created fields."""
from typing import Any


def audit(index: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if index.get("dynamic_mapping_enabled") and not index.get("total_fields_limit"):
        findings.append({"severity": "medium", "issue": "Index has dynamic mapping enabled with no total fields limit, risking a mapping explosion."})
    return findings
