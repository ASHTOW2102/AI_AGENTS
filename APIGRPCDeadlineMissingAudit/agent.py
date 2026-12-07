"""Flags gRPC client calls made with no deadline set, letting a hung downstream service block the caller indefinitely instead of failing fast."""
from typing import Any


def audit(rpc_call: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not rpc_call.get("deadline_set"):
        findings.append({"severity": "medium", "issue": "gRPC call has no deadline set, risking an indefinite block on a hung downstream service."})
    return findings
