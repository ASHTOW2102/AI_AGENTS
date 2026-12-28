"""Flags webhook configuration endpoints accepting user-supplied URLs with no internal-range validation."""

from typing import Any


def audit(webhook_configs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for config in webhook_configs:
        name = config.get("config_endpoint_name", "unknown")
        validates_against_internal_ranges = config.get("validates_against_internal_ip_ranges", False)
        follows_redirects = config.get("follows_redirects_on_delivery", False)
        delivery_runs_in_internal_network = config.get("delivery_worker_runs_in_internal_network", False)

        if validates_against_internal_ranges:
            continue

        if delivery_worker_in_internal := delivery_runs_in_internal_network:
            if follows_redirects:
                findings.append({
                    "severity": "high",
                    "issue": (
                        f"{name} accepts a user-supplied webhook URL with no internal-IP "
                        "validation, follows redirects on delivery, and the delivery worker "
                        "runs inside the internal network, enabling SSRF even past an initial "
                        "allowlist check via a redirect."
                    ),
                })
            else:
                findings.append({
                    "severity": "medium",
                    "issue": (
                        f"{name} accepts a user-supplied webhook URL with no internal-IP "
                        "validation, and the delivery worker runs inside the internal network."
                    ),
                })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} accepts a user-supplied webhook URL with no internal-IP "
                    "validation."
                ),
            })
    return findings
