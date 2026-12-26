"""Audit paginated list endpoints for missing a stable sort key, risking duplicate or skipped rows across pages."""
from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for ep in endpoints:
        path = ep.get("path", "<unknown>")
        sort_key_is_unique = ep.get("sort_key_is_unique", False)
        allows_concurrent_writes_during_paging = ep.get("allows_concurrent_writes_during_paging", False)

        if not sort_key_is_unique and allows_concurrent_writes_during_paging:
            findings.append({
                "severity": "high",
                "issue": f"Endpoint '{path}' paginates on a non-unique sort key while writes can occur mid-paging, risking duplicate or skipped rows.",
            })
        elif not sort_key_is_unique:
            findings.append({
                "severity": "medium",
                "issue": f"Endpoint '{path}' paginates on a non-unique sort key.",
            })
    return findings
