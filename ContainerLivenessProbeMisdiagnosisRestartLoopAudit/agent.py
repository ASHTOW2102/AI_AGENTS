"""Flags liveness probes that check an external dependency instead of local process health."""

from typing import Any


def audit(probes: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for probe in probes:
        name = probe.get("service_name", "unknown")
        checks_external_dependency = probe.get("liveness_checks_external_dependency", False)
        recent_restart_count = probe.get("recent_restart_count_24h", 0)
        dependency_had_outage = probe.get("dependency_had_recent_outage", False)

        if not checks_external_dependency:
            continue

        if recent_restart_count > 5 and dependency_had_outage:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name}'s liveness probe checks an external dependency, and it restarted "
                    f"{recent_restart_count} times in 24h coinciding with that dependency's "
                    "recent outage, a self-inflicted restart loop."
                ),
            })
        elif recent_restart_count > 5:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name}'s liveness probe checks an external dependency and it restarted "
                    f"{recent_restart_count} times in 24h."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name}'s liveness probe checks an external dependency rather than its "
                    "own process health."
                ),
            })
    return findings
