"""Audit mobile app version-gating configuration for missing forced-update enforcement on deprecated builds."""
from typing import Any


def audit(apps: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for app in apps:
        name = app.get("name", "<unknown>")
        min_supported_version_enforced = app.get("min_supported_version_enforced", False)
        pct_users_on_deprecated_api = app.get("pct_users_on_deprecated_api", 0)

        if not min_supported_version_enforced and pct_users_on_deprecated_api >= 10:
            findings.append({
                "severity": "high",
                "issue": f"App '{name}' has {pct_users_on_deprecated_api}% of users on a deprecated API with no forced-update gate.",
            })
        elif not min_supported_version_enforced and pct_users_on_deprecated_api > 0:
            findings.append({
                "severity": "medium",
                "issue": f"App '{name}' has some users on a deprecated API with no forced-update gate.",
            })
    return findings
