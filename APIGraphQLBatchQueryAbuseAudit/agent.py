"""Flags GraphQL endpoints that allow unbounded batched queries/mutations in a single request, enabling rate-limit bypass and resource exhaustion."""
from typing import Any


def audit(endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if endpoint.get("allows_batched_operations") and not endpoint.get("batch_size_limit"):
        findings.append({"severity": "high", "issue": "GraphQL endpoint allows unbounded batched operations, enabling rate-limit bypass."})
    return findings
