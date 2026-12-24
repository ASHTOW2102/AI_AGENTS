"""Audit data warehouse column metadata for PII columns that are missing sensitivity tags."""
from typing import Any


def audit(columns: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for col in columns:
        name = col.get("name", "<unknown>")
        looks_like_pii = col.get("looks_like_pii", False)
        tagged_as_sensitive = col.get("tagged_as_sensitive", False)
        is_queryable_by_analysts = col.get("is_queryable_by_analysts", False)

        if looks_like_pii and not tagged_as_sensitive and is_queryable_by_analysts:
            findings.append({
                "severity": "high",
                "issue": f"Column '{name}' looks like PII, is queryable by analysts, and is untagged, bypassing masking policies.",
            })
        elif looks_like_pii and not tagged_as_sensitive:
            findings.append({
                "severity": "medium",
                "issue": f"Column '{name}' looks like PII but has no sensitivity tag.",
            })
    return findings
