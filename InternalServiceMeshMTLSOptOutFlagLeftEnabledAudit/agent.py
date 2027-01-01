"""Audit service mesh mTLS opt-out flags left enabled past their migration window."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("mtls_opt_out_flag_enabled", False)
        flag_b = item.get("handles_cross_team_traffic", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Service '{name}' has mTLS opt-out enabled and handles cross-team traffic.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Service '{name}' has mTLS opt-out enabled.",
            })
    return findings
