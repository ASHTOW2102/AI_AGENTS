"""Flags API responses that leak internal implementation details (server version, stack traces, internal hostnames) via response headers."""
from typing import Any


def audit(response: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    headers = response.get("headers", {})
    leaky_headers = {"server", "x-powered-by", "x-internal-host"}
    leaked = leaky_headers.intersection(headers.keys())
    if leaked:
        findings.append({"severity": "low", "issue": f"Response leaks internal details via headers: {sorted(leaked)}."})
    return findings
