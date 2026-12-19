"""Audit server-side URL fetchers for missing SSRF address blocking."""
from typing import Any

BLOCKED_PREFIXES = ("169.254.", "127.", "10.", "192.168.", "172.16.")


def audit(fetchers: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for fetcher in fetchers:
        name = fetcher.get("name", "<unknown>")
        blocks_internal_ranges = fetcher.get("blocks_internal_ranges", False)
        resolves_user_supplied_url = fetcher.get("resolves_user_supplied_url", False)
        follows_redirects = fetcher.get("follows_redirects", True)

        if resolves_user_supplied_url and not blocks_internal_ranges:
            severity = "high" if follows_redirects else "medium"
            findings.append({
                "severity": severity,
                "issue": f"Fetcher '{name}' resolves user-supplied URLs without blocking internal address ranges.",
            })
    return findings
