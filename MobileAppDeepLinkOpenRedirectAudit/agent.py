"""Flags deep link handlers that open an unvalidated URL parameter in an in-app browser."""

from typing import Any


def audit(deep_links: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for link in deep_links:
        name = link.get("handler_name", "unknown")
        forwards_url_param = link.get("forwards_url_parameter_to_webview", False)
        has_allowlist = link.get("validates_against_allowlist", False)
        passes_auth_token = link.get("passes_auth_token_to_target", False)

        if not forwards_url_param or has_allowlist:
            continue

        if passes_auth_token:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} forwards an unvalidated URL parameter into an in-app WebView and "
                    "also passes along an auth token, enabling token theft via a crafted link."
                ),
            })
        else:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} forwards an unvalidated URL parameter into an in-app WebView with "
                    "no allowlist check, enabling phishing via a trusted-looking deep link."
                ),
            })
    return findings
