"""Audit API endpoints for missing request body size limits that expose them to resource-exhaustion uploads."""
from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for ep in endpoints:
        path = ep.get("path", "<unknown>")
        has_body_size_limit = ep.get("has_body_size_limit", False)
        accepts_file_upload = ep.get("accepts_file_upload", False)
        is_authenticated = ep.get("is_authenticated", True)

        if not has_body_size_limit and accepts_file_upload and not is_authenticated:
            findings.append({
                "severity": "high",
                "issue": f"Unauthenticated endpoint '{path}' accepts file uploads with no body size limit.",
            })
        elif not has_body_size_limit and accepts_file_upload:
            findings.append({
                "severity": "medium",
                "issue": f"Endpoint '{path}' accepts file uploads with no body size limit.",
            })
    return findings
