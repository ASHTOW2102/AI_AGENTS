"""Flags internal tools performing privileged actions under a shared account with no per-user attribution."""

from typing import Any


def audit(tools: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for tool in tools:
        name = tool.get("tool_name", "unknown")
        uses_shared_service_account = tool.get("uses_shared_service_account", False)
        logs_per_user_attribution = tool.get("logs_per_user_attribution", False)
        performs_destructive_actions = tool.get("performs_destructive_actions", False)
        user_count = tool.get("user_count_with_access", 0)

        if not uses_shared_service_account or logs_per_user_attribution:
            continue

        if performs_destructive_actions and user_count > 5:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} performs destructive actions under a shared service account with "
                    f"no per-user attribution, shared across {user_count} people, making it "
                    "impossible to trace which person triggered a given action."
                ),
            })
        elif performs_destructive_actions:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} performs destructive actions under a shared service account with "
                    "no per-user attribution."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} runs under a shared service account with no per-user attribution."
                ),
            })
    return findings
