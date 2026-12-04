"""Flags serverless functions whose measured cold start latency exceeds the configured acceptable threshold for latency-sensitive paths."""
from typing import Any


def audit(function: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    cold_start_ms = function.get("cold_start_ms", 0)
    max_acceptable_ms = function.get("max_acceptable_cold_start_ms")
    if max_acceptable_ms and cold_start_ms > max_acceptable_ms:
        findings.append({"severity": "low", "issue": f"Cold start latency ({cold_start_ms}ms) exceeds the acceptable threshold ({max_acceptable_ms}ms)."})
    return findings
