"""Flags serverless functions that need to reach a VPC-only resource but are not themselves attached to the VPC."""
from typing import Any


def audit(function: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if function.get("needs_vpc_resource_access") and not function.get("attached_to_vpc"):
        findings.append({"severity": "high", "issue": "Function needs VPC-only resource access but is not attached to the VPC."})
    return findings
