"""Flags API request/response logging configurations that record raw auth tokens or API keys in plaintext log output."""
from typing import Any


def audit(logging_config: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if logging_config.get("logs_request_headers") and not logging_config.get("auth_headers_redacted"):
        findings.append({"severity": "high", "issue": "Request logging captures headers without redacting auth tokens/API keys."})
    return findings
