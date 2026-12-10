"""Flags serverless functions with timeout settings too close to observed cold-start latency, risking spurious failures."""
from typing import Any


def audit(function_config: dict) -> list[dict[str, str]]:
    findings = []
    timeout = function_config.get("timeout_seconds", 3)
    cold_start = function_config.get("observed_cold_start_seconds", 0)
    if cold_start and timeout < cold_start * 1.5:
        findings.append({"severity": "medium", "issue": f"Timeout {timeout}s leaves little margin over observed cold start of {cold_start}s."})
    return findings
