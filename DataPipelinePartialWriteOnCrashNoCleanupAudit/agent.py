"""Audit data pipelines for partial writes left behind after a crash."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("no_cleanup_on_crash", False)
        flag_b = item.get("writes_directly_to_shared_table", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Pipeline '{name}' leaves partial writes on crash with no cleanup and writes directly to a shared table.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Pipeline '{name}' leaves partial writes on crash with no cleanup.",
            })
    return findings
