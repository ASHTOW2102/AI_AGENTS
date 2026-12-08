"""Flags production container images built on a full OS base image with a shell and package manager, instead of a distroless or minimal base that reduces the attack surface."""
from typing import Any


def audit(image: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if image.get("is_production_image") and image.get("includes_shell_and_package_manager"):
        findings.append({"severity": "low", "issue": "Production image includes a shell and package manager, expanding the attack surface unnecessarily."})
    return findings
