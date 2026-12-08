"""Flags cloud resources whose live configuration has drifted from the infrastructure-as-code definition that supposedly manages them, indicating an untracked manual change."""
from typing import Any


def audit(resource: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if resource.get("managed_by_iac") and resource.get("live_config_differs_from_iac"):
        findings.append({"severity": "medium", "issue": "Resource's live configuration has drifted from its IaC definition, indicating an untracked manual change."})
    return findings
