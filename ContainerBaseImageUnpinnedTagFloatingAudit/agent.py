"""Flags container builds referencing a base image by a floating, unpinned tag."""

from typing import Any


def audit(builds: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for build in builds:
        name = build.get("image_name", "unknown")
        base_image_tag = build.get("base_image_tag", "")
        pinned_to_digest = build.get("pinned_to_digest", False)
        is_floating_tag = base_image_tag in ("latest", "stable", "current") or (
            base_image_tag and "." not in base_image_tag and base_image_tag.isdigit()
        )
        deploys_to_production = build.get("deploys_to_production", False)

        if pinned_to_digest or not is_floating_tag:
            continue

        if deploys_to_production:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} references its base image by the floating tag '{base_image_tag}' "
                    "and deploys to production, letting an unreviewed upstream update "
                    "silently change what ships in the next build."
                ),
            })
        else:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} references its base image by the floating tag "
                    f"'{base_image_tag}' with no digest pin."
                ),
            })
    return findings
