"""Flags load balancers with no connection draining enabled, abruptly cutting off in-flight requests to an instance being deregistered during a deploy."""
from typing import Any


def audit(lb: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not lb.get("connection_draining_enabled"):
        findings.append({"severity": "medium", "issue": "Load balancer has no connection draining enabled."})
    return findings
