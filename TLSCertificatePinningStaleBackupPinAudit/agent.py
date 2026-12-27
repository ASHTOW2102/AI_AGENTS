"""Flags certificate-pinning configs whose backup pin is stale relative to the primary's rotation."""

from typing import Any


def audit(pinning_configs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for config in pinning_configs:
        name = config.get("app_name", "unknown")
        primary_days_until_rotation = config.get("primary_cert_days_until_rotation", 999)
        backup_days_until_expiry = config.get("backup_pin_days_until_expiry", 999)
        has_backup_pin = config.get("has_backup_pin", False)
        can_push_update_without_store_review = config.get("can_push_update_without_store_review", False)

        if not has_backup_pin:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} pins certificates with no backup pin configured, so rotating the "
                    "primary cert will hard-fail every installed app until an update ships."
                ),
            })
        elif backup_days_until_expiry <= primary_days_until_rotation and not can_push_update_without_store_review:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name}'s backup pin expires in {backup_days_until_expiry} days, before or "
                    f"around the primary cert's rotation in {primary_days_until_rotation} days, "
                    "and updates require store review with no fast path."
                ),
            })
        elif backup_days_until_expiry <= primary_days_until_rotation:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name}'s backup pin expires in {backup_days_until_expiry} days, before or "
                    f"around the primary cert's rotation in {primary_days_until_rotation} days."
                ),
            })
    return findings
