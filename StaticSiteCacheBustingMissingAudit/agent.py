"""Audit static asset references for missing cache-busting identifiers."""
from typing import Any


def audit(assets: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for asset in assets:
        path = asset.get("path", "<unknown>")
        has_content_hash_or_version = asset.get("has_content_hash_or_version", False)
        cdn_cache_ttl_seconds = asset.get("cdn_cache_ttl_seconds", 0)

        if not has_content_hash_or_version and cdn_cache_ttl_seconds >= 86400:
            findings.append({
                "severity": "high",
                "issue": f"Asset '{path}' has no cache-busting identifier and a {cdn_cache_ttl_seconds}s CDN TTL.",
            })
        elif not has_content_hash_or_version:
            findings.append({
                "severity": "medium",
                "issue": f"Asset '{path}' has no cache-busting identifier.",
            })
    return findings
