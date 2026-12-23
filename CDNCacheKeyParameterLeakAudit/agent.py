"""Audit CDN cache-key configurations for query parameters that cause private responses to be shared across users."""
from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for ep in endpoints:
        path = ep.get("path", "<unknown>")
        response_is_personalized = ep.get("response_is_personalized", False)
        cache_key_includes_auth_param = ep.get("cache_key_includes_auth_param", False)
        is_cached_at_cdn = ep.get("is_cached_at_cdn", False)

        if is_cached_at_cdn and response_is_personalized and not cache_key_includes_auth_param:
            findings.append({
                "severity": "high",
                "issue": f"Endpoint '{path}' returns personalized data and is CDN-cached without the auth identity in the cache key, risking cross-user data leakage.",
            })
        elif is_cached_at_cdn and response_is_personalized and not cache_key_includes_auth_param:
            findings.append({
                "severity": "medium",
                "issue": f"Endpoint '{path}' returns personalized data and is CDN-cached; verify the cache key scoping is correct.",
            })
    return findings
