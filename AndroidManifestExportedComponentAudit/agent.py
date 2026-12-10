"""Flags Android app components marked exported without an intent filter, unintentionally exposing them to other apps."""
from typing import Any


def audit(component: dict) -> list[dict[str, str]]:
    findings = []
    if component.get("exported") and not component.get("has_intent_filter") and not component.get("permission_required"):
        findings.append({"severity": "high", "issue": f"Component '{component.get('name', '?')}' is exported with no intent filter and no required permission."})
    return findings
