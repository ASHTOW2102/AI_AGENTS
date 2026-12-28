"""Flags batch endpoints returning 200 OK despite partial item failures inside the batch."""

from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for endpoint in endpoints:
        name = endpoint.get("endpoint_name", "unknown")
        returns_200_on_partial_failure = endpoint.get("returns_200_on_partial_failure", False)
        documents_per_item_status = endpoint.get("documents_per_item_status_field", False)
        recent_silent_failure_reports = endpoint.get("recent_silent_failure_reports", 0)

        if not returns_200_on_partial_failure:
            continue

        if not documents_per_item_status and recent_silent_failure_reports > 0:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} returns 200 OK on partial batch failure with no documented "
                    f"per-item status field, and has {recent_silent_failure_reports} reports "
                    "of callers missing failures silently."
                ),
            })
        elif not documents_per_item_status:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} returns 200 OK on partial batch failure with no documented "
                    "per-item status field for callers to check."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} returns 200 OK on partial batch failure, which is easy for "
                    "careless callers to misinterpret even though per-item status is documented."
                ),
            })
    return findings
