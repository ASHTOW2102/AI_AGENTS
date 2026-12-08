"""Flags load balancer listeners serving a leaf TLS certificate with no intermediate certificate chain attached, causing validation failures for clients that don't cache the intermediate."""
from typing import Any


def audit(listener: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not listener.get("intermediate_chain_attached"):
        findings.append({"severity": "medium", "issue": "Listener serves a leaf certificate with no intermediate chain attached."})
    return findings
