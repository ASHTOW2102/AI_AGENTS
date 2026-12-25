"""Audit notification sending code for channels that bypass the user's own opt-out preferences."""
from typing import Any


def audit(campaigns: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for c in campaigns:
        name = c.get("name", "<unknown>")
        respects_opt_out = c.get("respects_opt_out", False)
        is_marketing = c.get("is_marketing", False)
        channel = c.get("channel", "<unknown>")

        if is_marketing and not respects_opt_out:
            findings.append({
                "severity": "high",
                "issue": f"Marketing campaign '{name}' sends via '{channel}' without checking the user's opt-out preference.",
            })
        elif not respects_opt_out:
            findings.append({
                "severity": "medium",
                "issue": f"Campaign '{name}' sends via '{channel}' without checking the user's opt-out preference.",
            })
    return findings
