"""Flags data lake tables where schema inference drifted after a producer changed file structure."""

from typing import Any


def audit(tables: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for table in tables:
        name = table.get("table_name", "unknown")
        uses_schema_inference = table.get("uses_schema_inference", False)
        recent_inferred_schema_change = table.get("recent_inferred_schema_change_detected", False)
        has_schema_enforcement = table.get("has_explicit_schema_enforcement", False)
        downstream_breakage_reports = table.get("downstream_breakage_reports", 0)

        if not uses_schema_inference or has_schema_enforcement or not recent_inferred_schema_change:
            continue

        if downstream_breakage_reports > 0:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} relies on schema inference and a recent inferred schema change "
                    f"has already caused {downstream_breakage_reports} downstream breakage "
                    "report(s)."
                ),
            })
        else:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} relies on schema inference and a recent producer change shifted "
                    "the inferred schema, with no enforcement to catch it early."
                ),
            })
    return findings
