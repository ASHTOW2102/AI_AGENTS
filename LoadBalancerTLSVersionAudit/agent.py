"""Flags load balancer listeners that still permit deprecated TLS versions (TLS 1.0/1.1) instead of requiring TLS 1.2 or newer."""
from typing import Any


def audit(listener: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    min_version = listener.get("min_tls_version", "")
    if min_version in ("TLSv1.0", "TLSv1.1"):
        findings.append({"severity": "high", "issue": f"Listener permits deprecated {min_version}; should require TLS 1.2 or newer."})
    return findings
