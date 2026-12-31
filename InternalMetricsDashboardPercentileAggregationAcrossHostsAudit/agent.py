"""Flags dashboards that average per-host percentile latency values instead of aggregating raw data."""

from typing import Any


def audit(dashboards: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for dashboard in dashboards:
        name = dashboard.get("dashboard_name", "unknown")
        averages_percentiles_across_hosts = dashboard.get("averages_per_host_percentiles", False)
        used_for_slo_reporting = dashboard.get("used_for_slo_reporting", False)
        host_count = dashboard.get("host_count", 0)

        if not averages_percentiles_across_hosts:
            continue

        if used_for_slo_reporting and host_count > 10:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} averages per-host p99 latency across {host_count} hosts for SLO "
                    "reporting, a mathematically invalid aggregation that can mask which "
                    "specific hosts are actually breaching latency targets."
                ),
            })
        elif used_for_slo_reporting:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} averages per-host percentile latency across hosts for SLO "
                    "reporting, an invalid aggregation method."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} averages per-host percentile latency across hosts, which hides "
                    "which specific hosts are struggling."
                ),
            })
    return findings
