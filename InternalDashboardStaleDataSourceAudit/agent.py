"""Audit internal dashboards for ones still pointed at a deprecated or frozen data source."""
from typing import Any


def audit(dashboards: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for dash in dashboards:
        name = dash.get("name", "<unknown>")
        data_source_is_deprecated = dash.get("data_source_is_deprecated", False)
        views_last_30_days = dash.get("views_last_30_days", 0)
        used_for_decisions = dash.get("used_for_decisions", False)

        if data_source_is_deprecated and used_for_decisions and views_last_30_days > 0:
            findings.append({
                "severity": "high",
                "issue": f"Dashboard '{name}' is used for decisions but reads from a deprecated data source and was viewed {views_last_30_days} times last month.",
            })
        elif data_source_is_deprecated and views_last_30_days > 0:
            findings.append({
                "severity": "medium",
                "issue": f"Dashboard '{name}' reads from a deprecated data source and was viewed {views_last_30_days} times last month.",
            })
    return findings
