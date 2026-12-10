"""Flags gRPC services that do not propagate deadlines to downstream calls, risking resource exhaustion from abandoned work."""
from typing import Any


def audit(service: dict) -> list[dict[str, str]]:
    findings = []
    if not service.get("propagates_deadline"):
        findings.append({"severity": "medium", "issue": "Deadlines are not propagated to downstream gRPC calls."})
    if not service.get("has_default_deadline") and not service.get("propagates_deadline"):
        findings.append({"severity": "high", "issue": "No default deadline and no propagation, so calls can run unbounded."})
    return findings
