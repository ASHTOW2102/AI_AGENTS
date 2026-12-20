"""Audit internal tools for missing application-level authentication."""
from typing import Any


def audit(tools: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for tool in tools:
        name = tool.get("name", "<unknown>")
        requires_app_level_auth = tool.get("requires_app_level_auth", False)
        relies_on_network_trust_only = tool.get("relies_on_network_trust_only", False)
        grants_destructive_actions = tool.get("grants_destructive_actions", False)

        if relies_on_network_trust_only and not requires_app_level_auth and grants_destructive_actions:
            findings.append({
                "severity": "high",
                "issue": f"Tool '{name}' grants destructive actions behind network trust only, no app-level auth.",
            })
        elif relies_on_network_trust_only and not requires_app_level_auth:
            findings.append({
                "severity": "medium",
                "issue": f"Tool '{name}' relies solely on network-location trust for access.",
            })
    return findings
