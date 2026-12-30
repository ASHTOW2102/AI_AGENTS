"""Flags MFA recovery code systems that allow a code to be reused after first consumption."""

from typing import Any


def audit(systems: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for system in systems:
        name = system.get("system_name", "unknown")
        marks_code_consumed_on_use = system.get("marks_code_consumed_on_use", False)
        recent_reuse_detected_count = system.get("recent_reuse_detected_count", 0)
        protects_account_takeover_path = system.get("protects_account_takeover_sensitive_path", False)

        if marks_code_consumed_on_use:
            continue

        if recent_reuse_detected_count > 0 and protects_account_takeover_path:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} allows recovery code reuse and has {recent_reuse_detected_count} "
                    "detected reuse events on a path that protects against account takeover."
                ),
            })
        elif recent_reuse_detected_count > 0:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} allows recovery code reuse with {recent_reuse_detected_count} "
                    "detected reuse events."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} does not mark recovery codes consumed on use, though no reuse "
                    "has been detected yet."
                ),
            })
    return findings
