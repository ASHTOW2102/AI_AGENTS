"""Audit HTTP client retry behavior for ignoring Retry-After."""
from typing import Any


def audit(clients: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for client in clients:
        name = client.get("name", "<unknown>")
        honors_retry_after = client.get("honors_retry_after", False)
        retries_on_429 = client.get("retries_on_429", False)
        retries_on_503 = client.get("retries_on_503", False)

        if (retries_on_429 or retries_on_503) and not honors_retry_after:
            findings.append({
                "severity": "high",
                "issue": f"Client '{name}' retries on throttling responses without honoring Retry-After.",
            })
    return findings
