"""Flags file upload endpoints with no content-type allowlist, letting a client upload an executable or script disguised with any extension."""
from typing import Any


def audit(upload_endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not upload_endpoint.get("validates_content_type_allowlist"):
        findings.append({"severity": "high", "issue": "Upload endpoint has no content-type allowlist."})
    return findings
