"""Flags CDN cache configurations that ignore query strings when caching responses that vary by query parameter."""
from typing import Any


def audit(cdn_config: dict) -> list[dict[str, str]]:
    findings = []
    if not cdn_config.get("cache_by_query_string") and cdn_config.get("responses_vary_by_query"):
        findings.append({"severity": "high", "issue": "Responses vary by query string but CDN caches without including it in the cache key, risking cache poisoning."})
    if cdn_config.get("cache_by_query_string") and not cdn_config.get("allowed_query_params"):
        findings.append({"severity": "low", "issue": "Caching by full query string without an allow-list fragments the cache unnecessarily."})
    return findings
