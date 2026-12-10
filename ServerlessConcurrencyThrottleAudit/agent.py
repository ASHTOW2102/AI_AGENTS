"""Flags serverless functions without reserved or provisioned concurrency limits, risking downstream resource exhaustion under burst traffic."""
from typing import Any


def audit(function_config: dict) -> list[dict[str, str]]:
    findings = []
    if not function_config.get("reserved_concurrency") and function_config.get("calls_limited_downstream"):
        findings.append({"severity": "high", "issue": "No reserved concurrency limit set despite calling a downstream service with limited capacity."})
    return findings
