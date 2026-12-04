"""Flags mobile app network clients with no TLS certificate pinning, leaving them vulnerable to interception via a trusted-but-malicious or mis-issued certificate."""
from typing import Any


def audit(network_client: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not network_client.get("certificate_pinning_enabled"):
        findings.append({"severity": "medium", "issue": "No certificate pinning configured; vulnerable to MITM via a rogue trusted certificate."})
    return findings
