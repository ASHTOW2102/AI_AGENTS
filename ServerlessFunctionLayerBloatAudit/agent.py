"""Flags serverless function deployment packages whose layer size has exceeded the configured size threshold, slowing cold starts and risking the platform's package size limit."""
from typing import Any


def audit(function: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    layer_size_mb = function.get("layer_size_mb", 0)
    threshold_mb = function.get("max_recommended_layer_size_mb")
    if threshold_mb and layer_size_mb > threshold_mb:
        findings.append({"severity": "low", "issue": f"Layer size ({layer_size_mb}MB) exceeds the recommended threshold ({threshold_mb}MB)."})
    return findings
