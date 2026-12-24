"""Audit search ranking pipelines for missing click/conversion feedback signals."""
from typing import Any


def audit(indexes: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for idx in indexes:
        name = idx.get("name", "<unknown>")
        uses_click_feedback = idx.get("uses_click_feedback", False)
        zero_result_rate_pct = idx.get("zero_result_rate_pct", 0)

        if not uses_click_feedback and zero_result_rate_pct >= 15:
            findings.append({
                "severity": "high",
                "issue": f"Search index '{name}' has a {zero_result_rate_pct}% zero-result rate and does not use click feedback to retune ranking.",
            })
        elif not uses_click_feedback:
            findings.append({
                "severity": "medium",
                "issue": f"Search index '{name}' ranking does not incorporate click or conversion feedback.",
            })
    return findings
