"""Flags serverless functions with no reserved concurrency limit, allowing a single function to consume the entire account-wide concurrency pool and starve other functions."""
from typing import Any


def audit(function: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if function.get("is_critical_path") and not function.get("reserved_concurrency_limit"):
        findings.append({"severity": "medium", "issue": "Critical function has no reserved concurrency limit and can be starved by other functions."})
    return findings
