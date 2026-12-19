"""Audit admin/debug panels for discoverable default paths."""
from typing import Any

DEFAULT_PATHS = {"/admin", "/debug", "/_debug", "/phpmyadmin", "/management"}


def audit(routes: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for route in routes:
        path = route.get("path", "")
        is_restricted_to_internal_network = route.get("is_restricted_to_internal_network", False)
        requires_authentication = route.get("requires_authentication", False)

        if path in DEFAULT_PATHS and not is_restricted_to_internal_network and not requires_authentication:
            findings.append({
                "severity": "high",
                "issue": f"Route '{path}' is a well-known admin path with no auth or network restriction.",
            })
        elif path in DEFAULT_PATHS and not is_restricted_to_internal_network:
            findings.append({
                "severity": "medium",
                "issue": f"Route '{path}' is a well-known admin path reachable from outside the internal network.",
            })
    return findings
