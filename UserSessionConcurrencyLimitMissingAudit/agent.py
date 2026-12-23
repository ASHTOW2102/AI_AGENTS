"""Audit user authentication sessions for missing concurrent-session limits."""
from typing import Any


def audit(accounts: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for acct in accounts:
        name = acct.get("name", "<unknown>")
        concurrent_sessions = acct.get("concurrent_sessions", 0)
        max_allowed_sessions = acct.get("max_allowed_sessions", 0)
        is_privileged_account = acct.get("is_privileged_account", False)

        if is_privileged_account and max_allowed_sessions == 0:
            findings.append({
                "severity": "high",
                "issue": f"Privileged account '{name}' has no concurrent-session limit configured ({concurrent_sessions} active now).",
            })
        elif max_allowed_sessions == 0 and concurrent_sessions >= 10:
            findings.append({
                "severity": "medium",
                "issue": f"Account '{name}' has {concurrent_sessions} concurrent sessions with no configured limit.",
            })
    return findings
