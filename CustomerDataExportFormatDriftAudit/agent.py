"""Audit customer data export jobs for schema drift against the documented export contract."""
from typing import Any


def audit(exports: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for exp in exports:
        name = exp.get("name", "<unknown>")
        missing_documented_fields = exp.get("missing_documented_fields", [])
        undocumented_new_fields = exp.get("undocumented_new_fields", [])

        if missing_documented_fields:
            findings.append({
                "severity": "high",
                "issue": f"Export '{name}' is missing documented fields: {', '.join(missing_documented_fields)}.",
            })
        elif undocumented_new_fields:
            findings.append({
                "severity": "medium",
                "issue": f"Export '{name}' emits undocumented fields: {', '.join(undocumented_new_fields)}.",
            })
    return findings
