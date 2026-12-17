"""Audit paginated endpoints for opaque-cursor leakage."""
from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for endpoint in endpoints:
        name = endpoint.get("name", "<unknown>")
        cursor_is_opaque = endpoint.get("cursor_is_opaque", True)
        exposes_internal_id = endpoint.get("exposes_internal_id", False)
        is_public = endpoint.get("is_public", False)

        if not cursor_is_opaque and exposes_internal_id and is_public:
            findings.append({
                "severity": "high",
                "issue": f"Public endpoint '{name}' exposes raw internal IDs as pagination cursors.",
            })
        elif not cursor_is_opaque:
            findings.append({
                "severity": "medium",
                "issue": f"Endpoint '{name}' uses a non-opaque pagination cursor.",
            })
    return findings
