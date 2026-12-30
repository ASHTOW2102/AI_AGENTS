"""Flags dependent feature flags with no runtime check that their prerequisite flag is enabled."""

from typing import Any


def audit(flags: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for flag in flags:
        name = flag.get("flag_name", "unknown")
        has_prerequisite_flag = flag.get("has_prerequisite_flag", False)
        checks_prerequisite_at_runtime = flag.get("checks_prerequisite_at_runtime", False)
        prerequisite_currently_disabled_somewhere = flag.get("prerequisite_disabled_in_some_environment", False)
        affects_critical_path = flag.get("affects_critical_path", False)

        if not has_prerequisite_flag or checks_prerequisite_at_runtime:
            continue

        if prerequisite_currently_disabled_somewhere and affects_critical_path:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} assumes its prerequisite flag is enabled with no runtime check, "
                    "and that prerequisite is currently disabled in at least one environment "
                    "on a critical path."
                ),
            })
        elif prerequisite_currently_disabled_somewhere:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} assumes its prerequisite flag is enabled with no runtime check, "
                    "and the prerequisite is currently disabled in at least one environment."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} assumes its prerequisite flag is enabled with no runtime check."
                ),
            })
    return findings
