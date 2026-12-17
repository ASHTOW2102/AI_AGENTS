"""Audit container images for stale base-image versions."""
from typing import Any


def audit(images: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for image in images:
        name = image.get("name", "<unknown>")
        base_image_age_days = image.get("base_image_age_days", 0)
        known_cves_in_base = image.get("known_cves_in_base", 0)

        if base_image_age_days > 180 and known_cves_in_base > 0:
            findings.append({
                "severity": "high",
                "issue": f"Image '{name}' uses a base image {base_image_age_days} days old with {known_cves_in_base} known CVEs.",
            })
        elif base_image_age_days > 180:
            findings.append({
                "severity": "medium",
                "issue": f"Image '{name}' uses a base image {base_image_age_days} days old.",
            })
    return findings
