"""Flags Dockerfiles that copy the full source tree before installing dependencies, busting the layer cache and forcing a full dependency reinstall on every code change."""
from typing import Any


def audit(dockerfile: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if dockerfile.get("copies_full_source_before_dependency_install"):
        findings.append({"severity": "low", "issue": "Full source is copied before dependency install, busting the layer cache on every code change."})
    return findings
