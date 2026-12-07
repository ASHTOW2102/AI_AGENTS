"""Flags network ACLs where a broad deny rule has a lower rule number than a more specific allow rule intended to override it, causing the allow rule to never be reached."""
from typing import Any


def audit(acl: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    deny_rule_number = acl.get("broad_deny_rule_number")
    allow_rule_number = acl.get("specific_allow_rule_number")
    if deny_rule_number is not None and allow_rule_number is not None and deny_rule_number < allow_rule_number:
        findings.append({"severity": "high", "issue": "Broad deny rule is evaluated before the specific allow rule meant to override it."})
    return findings
