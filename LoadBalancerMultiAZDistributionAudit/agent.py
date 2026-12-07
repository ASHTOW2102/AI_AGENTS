"""Flags load balancers whose registered targets are concentrated in a single availability zone, eliminating the redundancy multi-AZ deployment was meant to provide."""
from typing import Any


def audit(load_balancer: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    az_distribution = load_balancer.get("targets_per_az", {})
    if len(az_distribution) == 1 and load_balancer.get("expected_multi_az"):
        findings.append({"severity": "high", "issue": "All targets are concentrated in a single availability zone, eliminating multi-AZ redundancy."})
    return findings
