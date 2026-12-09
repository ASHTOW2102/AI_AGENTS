"""Flags Terraform backends storing state files without encryption at rest."""
from typing import Any


def audit(backend: dict) -> list[dict[str, str]]:
    findings = []
    if not backend.get("encrypted"):
        findings.append({"severity": "high", "issue": "Terraform state backend does not encrypt state at rest."})
    if backend.get("type") == "local" and backend.get("contains_secrets"):
        findings.append({"severity": "critical", "issue": "Local backend stores state containing secrets."})
    return findings
