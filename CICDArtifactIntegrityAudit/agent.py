"""Flags CI/CD pipelines that deploy build artifacts without verifying a checksum or signature produced at build time."""
from typing import Any


def audit(pipeline: dict) -> list[dict[str, str]]:
    findings = []
    if not pipeline.get("verifies_artifact_checksum"):
        findings.append({"severity": "high", "issue": "Pipeline deploys artifacts without checksum verification, risking tampering between build and deploy."})
    if pipeline.get("artifact_storage") == "public" and not pipeline.get("artifact_signed"):
        findings.append({"severity": "critical", "issue": "Artifacts stored in a public location without being signed."})
    return findings
