"""Flags CI/CD pipeline configuration files that contain hardcoded credentials instead of referencing a secrets manager or encrypted variable store."""
from typing import Any


def audit(ci_config: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if ci_config.get("contains_hardcoded_secret"):
        findings.append({"severity": "high", "issue": "CI/CD config contains a hardcoded secret instead of a secrets manager reference."})
    return findings
