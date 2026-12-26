"""Audit API gateway CORS configurations for a wildcard allowed-origin combined with credentialed requests."""
from typing import Any


def audit(configs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for cfg in configs:
        name = cfg.get("name", "<unknown>")
        allowed_origin = cfg.get("allowed_origin", "")
        allows_credentials = cfg.get("allows_credentials", False)
        reflects_origin_header = cfg.get("reflects_origin_header", False)

        if allowed_origin == "*" and allows_credentials:
            findings.append({
                "severity": "high",
                "issue": f"API '{name}' advertises a wildcard CORS origin while allowing credentials, which browsers reject but signals a broken trust boundary.",
            })
        elif reflects_origin_header and allows_credentials:
            findings.append({
                "severity": "medium",
                "issue": f"API '{name}' reflects the request's Origin header back with credentials allowed, effectively acting as a wildcard for any origin.",
            })
    return findings
