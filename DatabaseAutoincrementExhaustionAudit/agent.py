"""Flags auto-increment primary key columns whose current value has crossed the configured warning ratio of the column type's maximum range, risking insert failures once exhausted."""
from typing import Any


def audit(column: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    current_value = column.get("current_value", 0)
    max_value = column.get("type_max_value")
    warning_ratio = column.get("warning_ratio", 0.9)
    if max_value and current_value > max_value * warning_ratio:
        findings.append({"severity": "high", "issue": "Auto-increment column is approaching the maximum value of its type."})
    return findings
