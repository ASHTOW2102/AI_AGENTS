"""Flags API endpoints accepting request bodies with no maximum size limit enforced, allowing a single oversized payload to exhaust memory or disk buffering."""
from typing import Any


def audit(endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not endpoint.get("max_body_size_bytes"):
        findings.append({"severity": "medium", "issue": "Endpoint enforces no maximum request body size, risking resource exhaustion from oversized payloads."})
    return findings
