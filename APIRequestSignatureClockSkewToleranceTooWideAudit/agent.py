"""Flags HMAC request signature validation with an overly wide timestamp tolerance window."""

from typing import Any


def audit(validators: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for validator in validators:
        name = validator.get("api_name", "unknown")
        tolerance_seconds = validator.get("timestamp_tolerance_seconds", 0)
        typical_clock_drift_seconds = validator.get("typical_client_clock_drift_seconds", 5)
        protects_state_changing_operation = validator.get("protects_state_changing_operation", False)

        if tolerance_seconds <= typical_clock_drift_seconds * 4:
            continue

        if protects_state_changing_operation and tolerance_seconds >= 300:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} accepts a {tolerance_seconds}s timestamp tolerance protecting a "
                    f"state-changing operation, far beyond the {typical_clock_drift_seconds}s "
                    "typical clock drift, extending a captured request's replay window."
                ),
            })
        elif tolerance_seconds >= 300:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} accepts a {tolerance_seconds}s timestamp tolerance, far beyond "
                    f"the {typical_clock_drift_seconds}s typical clock drift."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name}'s timestamp tolerance ({tolerance_seconds}s) is wider than the "
                    f"typical clock drift ({typical_clock_drift_seconds}s) warrants."
                ),
            })
    return findings
