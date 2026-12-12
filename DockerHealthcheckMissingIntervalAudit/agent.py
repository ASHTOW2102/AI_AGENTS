"""Flags Docker container healthchecks configured with an interval too long to catch failures promptly."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("healthcheck_interval_s", 0)
    limit = resource.get("max_healthcheck_interval_s")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Healthcheck interval of {value} exceeds the configured limit of {limit}."})
    return findings
