"""Flags container images built on a base image whose end-of-life date has already passed, meaning it no longer receives security patches."""
from typing import Any


def audit(image: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if image.get("base_image_eol_date_passed"):
        findings.append({"severity": "high", "issue": "Base image's end-of-life date has passed; it no longer receives security patches."})
    return findings
