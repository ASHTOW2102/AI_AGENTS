"""Flags expensive endpoints that do not collapse concurrent identical requests into one execution, letting a client's naive retry storm multiply redundant work."""
from typing import Any


def audit(endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if endpoint.get("is_expensive_operation") and not endpoint.get("collapses_concurrent_identical_requests"):
        findings.append({"severity": "medium", "issue": "Expensive endpoint does not collapse concurrent identical requests."})
    return findings
