"""Flags unexplained configuration drift between staging and production for the same service."""

from typing import Any


def audit(configs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for config in configs:
        name = config.get("service_name", "unknown")
        key = config.get("config_key", "")
        staging_value = config.get("staging_value")
        production_value = config.get("production_value")
        is_intentional_override = config.get("is_intentional_override", False)
        affects_feature_behavior = config.get("affects_feature_behavior", False)

        if staging_value == production_value or is_intentional_override:
            continue

        if affects_feature_behavior:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name}.{key} differs between staging ({staging_value}) and production "
                    f"({production_value}) with no recorded intentional override, and it "
                    "affects feature behavior, so staging tests may not reflect prod."
                ),
            })
        elif key.lower().endswith(("timeout", "limit", "threshold")):
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name}.{key} differs between staging ({staging_value}) and production "
                    f"({production_value}) with no recorded intentional override."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name}.{key} differs between staging ({staging_value}) and production "
                    f"({production_value}) with no recorded intentional override."
                ),
            })
    return findings
