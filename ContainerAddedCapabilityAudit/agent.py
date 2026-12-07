"""Flags containers that add Linux capabilities (e.g. SYS_ADMIN, NET_ADMIN) beyond the default set without a documented justification, expanding the kernel attack surface."""
from typing import Any


def audit(container: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    added_caps = container.get("added_capabilities", [])
    if added_caps and not container.get("justification_documented"):
        findings.append({"severity": "high", "issue": f"Container adds capabilities {added_caps} with no documented justification."})
    return findings
