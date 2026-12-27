"""Flags clients that ignore the Retry-After header on 429 responses and retry immediately."""

from typing import Any


def audit(clients: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for client in clients:
        name = client.get("client_name", "unknown")
        received_429_recently = client.get("received_429_recently", False)
        honors_retry_after = client.get("honors_retry_after_header", False)
        retry_interval_ms = client.get("actual_retry_interval_ms", 0)
        retry_after_ms = client.get("server_retry_after_ms", 0)
        request_volume = client.get("daily_request_volume", 0)

        if not received_429_recently or honors_retry_after:
            continue

        if retry_interval_ms < retry_after_ms and request_volume > 10_000:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} retries after {retry_interval_ms}ms, ignoring the server's "
                    f"{retry_after_ms}ms Retry-After header, at {request_volume} requests/day, "
                    "compounding the overload it already triggered."
                ),
            })
        elif retry_interval_ms < retry_after_ms:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} retries after {retry_interval_ms}ms, ignoring the server's "
                    f"{retry_after_ms}ms Retry-After header."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} does not read the Retry-After header at all, even though its "
                    "current retry interval happens to be compliant."
                ),
            })
    return findings
