"""Flags service mesh namespaces running in permissive mTLS mode instead of strict, allowing unencrypted traffic."""
from typing import Any


def audit(namespace: dict) -> list[dict[str, str]]:
    findings = []
    mode = namespace.get("mtls_mode", "permissive")
    if mode == "permissive":
        findings.append({"severity": "high", "issue": "Namespace mTLS mode is 'permissive', allowing plaintext traffic alongside encrypted."})
    if mode == "disabled" and namespace.get("handles_sensitive_data"):
        findings.append({"severity": "critical", "issue": "mTLS is disabled for a namespace handling sensitive data."})
    return findings
