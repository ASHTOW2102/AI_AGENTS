"""Flags container images in the registry that lack a verified signature before deployment."""
from typing import Any


def audit(image: dict) -> list[dict[str, str]]:
    findings = []
    if not image.get("signature_verified") and image.get("deployment_target") == "production":
        findings.append({"severity": "critical", "issue": "Unsigned image is deployed to production."})
    if not image.get("signed_at_build"):
        findings.append({"severity": "medium", "issue": "Image was not signed at build time."})
    return findings
