"""Flags serverless functions attached to a VPC with no warm ENI pool configured, incurring extra cold-start latency from on-demand network interface creation."""
from typing import Any


def audit(function: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if function.get("vpc_attached") and not function.get("warm_eni_pool_enabled"):
        findings.append({"severity": "low", "issue": "VPC-attached function has no warm ENI pool, incurring extra cold-start latency."})
    return findings
