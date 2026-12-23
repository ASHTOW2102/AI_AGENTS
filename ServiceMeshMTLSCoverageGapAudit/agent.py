"""Audit service-mesh mTLS enforcement coverage across internal service-to-service traffic."""
from typing import Any


def audit(services: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for svc in services:
        name = svc.get("name", "<unknown>")
        mtls_mode = svc.get("mtls_mode", "disabled")
        handles_sensitive_data = svc.get("handles_sensitive_data", False)

        if handles_sensitive_data and mtls_mode == "disabled":
            findings.append({
                "severity": "high",
                "issue": f"Service '{name}' handles sensitive data but has mTLS disabled mesh-wide.",
            })
        elif mtls_mode == "permissive":
            findings.append({
                "severity": "medium",
                "issue": f"Service '{name}' allows plaintext fallback under permissive mTLS mode.",
            })
    return findings
