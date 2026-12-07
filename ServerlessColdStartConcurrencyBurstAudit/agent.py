"""Flags serverless functions whose burst concurrency limit is lower than the peak concurrent invocation count observed, causing throttled invocations during traffic spikes."""
from typing import Any


def audit(function: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    peak_concurrency = function.get("peak_concurrent_invocations", 0)
    burst_limit = function.get("burst_concurrency_limit")
    if burst_limit and peak_concurrency > burst_limit:
        findings.append({"severity": "medium", "issue": f"Peak concurrency ({peak_concurrency}) exceeds the burst concurrency limit ({burst_limit}), causing throttling."})
    return findings
