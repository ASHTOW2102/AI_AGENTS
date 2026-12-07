"""Flags container runtimes/admission controllers with no image signature verification enforced, allowing an unsigned or tampered image to be pulled and run."""
from typing import Any


def audit(cluster: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not cluster.get("image_signature_verification_enforced"):
        findings.append({"severity": "high", "issue": "Cluster does not enforce image signature verification, allowing unsigned or tampered images to run."})
    return findings
