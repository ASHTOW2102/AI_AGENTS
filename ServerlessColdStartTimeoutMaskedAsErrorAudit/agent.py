"""Audit serverless functions whose cold start exceeds the caller's timeout."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("cold_start_exceeds_client_timeout", False)
        flag_b = item.get("retried_by_client_as_transient", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Function '{name}' can cold-start past the client timeout and gets blindly retried as transient.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Function '{name}' can cold-start past the client timeout.",
            })
    return findings
