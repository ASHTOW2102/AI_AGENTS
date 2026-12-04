"""Flags git submodules pointing at non-HTTPS or otherwise untrusted remote URLs, risking code injection during checkout/clone."""
from typing import Any


def audit(submodule: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    url = submodule.get("url", "")
    if url and not url.startswith("https://"):
        findings.append({"severity": "high", "issue": f"Submodule URL '{url}' does not use HTTPS, risking tampered checkout."})
    return findings
