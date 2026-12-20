"""Audit multi-tenant tables for missing database-level row security."""
from typing import Any


def audit(tables: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for table in tables:
        name = table.get("name", "<unknown>")
        has_row_level_security = table.get("has_row_level_security", False)
        relies_on_app_layer_filtering_only = table.get("relies_on_app_layer_filtering_only", False)
        stores_sensitive_data = table.get("stores_sensitive_data", False)

        if relies_on_app_layer_filtering_only and not has_row_level_security and stores_sensitive_data:
            findings.append({
                "severity": "high",
                "issue": f"Table '{name}' stores sensitive tenant data with no database-level row security backstop.",
            })
        elif relies_on_app_layer_filtering_only and not has_row_level_security:
            findings.append({
                "severity": "medium",
                "issue": f"Table '{name}' relies solely on application-layer tenant filtering.",
            })
    return findings
