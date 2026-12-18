"""Audit long-fully-rolled-out feature flags for removal candidacy."""
from typing import Any


def audit(flags: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for flag in flags:
        name = flag.get("name", "<unknown>")
        rollout_percent = flag.get("rollout_percent", 0)
        days_at_full_rollout = flag.get("days_at_full_rollout", 0)
        still_gates_code = flag.get("still_gates_code", True)

        if rollout_percent >= 100 and days_at_full_rollout >= 90 and still_gates_code:
            findings.append({
                "severity": "medium",
                "issue": f"Flag '{name}' has been at 100% rollout for {days_at_full_rollout} days and should be removed.",
            })
        elif rollout_percent >= 100 and days_at_full_rollout >= 30 and still_gates_code:
            findings.append({
                "severity": "low",
                "issue": f"Flag '{name}' has been at 100% rollout for {days_at_full_rollout} days.",
            })
    return findings
