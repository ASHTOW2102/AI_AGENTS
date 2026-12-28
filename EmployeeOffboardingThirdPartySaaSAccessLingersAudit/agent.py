"""Flags offboarded employees with lingering access to SaaS tools not wired into central SSO."""

from typing import Any


def audit(offboardings: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for offboarding in offboardings:
        name = offboarding.get("employee_id", "unknown")
        is_offboarded = offboarding.get("is_offboarded", False)
        tool_connected_to_sso = offboarding.get("tool_connected_to_sso", False)
        days_since_offboarding = offboarding.get("days_since_offboarding", 0)
        tool_name = offboarding.get("tool_name", "a third-party tool")
        tool_has_sensitive_data = offboarding.get("tool_has_sensitive_data", False)

        if not is_offboarded or tool_connected_to_sso:
            continue

        if days_since_offboarding > 7 and tool_has_sensitive_data:
            findings.append({
                "severity": "high",
                "issue": (
                    f"Offboarded employee {name} may still have active access to {tool_name} "
                    f"{days_since_offboarding} days after offboarding, since it isn't connected "
                    "to SSO, and the tool holds sensitive data."
                ),
            })
        elif days_since_offboarding > 7:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"Offboarded employee {name} may still have active access to {tool_name} "
                    f"{days_since_offboarding} days after offboarding."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"Offboarded employee {name}'s access to {tool_name} can't be centrally "
                    "confirmed revoked since it isn't connected to SSO."
                ),
            })
    return findings
