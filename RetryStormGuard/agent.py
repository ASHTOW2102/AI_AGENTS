"""Flags clients that retry failed requests without jittered backoff, so a transient outage causes every client to hammer the service back online in lockstep."""
from typing import Any


def audit(client: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if client.get("retries_on_failure") and not client.get("uses_jittered_backoff"):
        findings.append({"severity": "high", "issue": "Client retries on failure with no jittered backoff, risking a synchronized retry storm."})
    return findings
