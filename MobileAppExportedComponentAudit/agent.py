"""Flags Android app components (activities, services, receivers) marked exported with no permission restriction, allowing any other app on the device to invoke them."""
from typing import Any


def audit(component: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if component.get("exported") and not component.get("permission_required"):
        findings.append({"severity": "high", "issue": "Component is exported with no required permission, invocable by any app on the device."})
    return findings
