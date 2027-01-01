"""Audit mobile app force-update checks for excluding offline users."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("force_update_check_requires_network", False)
        flag_b = item.get("blocks_app_launch_until_checked", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Force-update check for '{name}' requires network and blocks launch until checked.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Force-update check for '{name}' requires network.",
            })
    return findings
