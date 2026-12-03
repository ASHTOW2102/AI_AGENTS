"""Flags endpoints that reflect user input into response headers without sanitizing it, enabling header/CRLF injection and response splitting."""
from typing import Any


def audit(endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if endpoint.get("reflects_user_input_in_response_headers") and not endpoint.get("sanitizes_header_values"):
        findings.append({"severity": "high", "issue": "User input is reflected into response headers without sanitization."})
    return findings
