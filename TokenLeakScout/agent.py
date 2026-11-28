"""Flags endpoints that accept an auth token in the URL query string, where it ends up captured in server, proxy, and browser history logs."""
from typing import Any


def audit(endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if endpoint.get("passes_auth_token_in_url_query_string"):
        findings.append({"severity": "high", "issue": "Auth token is passed in the URL query string, ending up in access logs and browser history."})
    return findings
