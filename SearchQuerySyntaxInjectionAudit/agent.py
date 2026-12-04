"""Flags search endpoints that interpolate raw user input into a query-language string (e.g. Lucene/Elasticsearch DSL) without escaping reserved syntax characters."""
from typing import Any


def audit(search_endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if search_endpoint.get("builds_query_via_string_interpolation") and not search_endpoint.get("escapes_reserved_characters"):
        findings.append({"severity": "high", "issue": "Search query is built via string interpolation without escaping reserved query syntax."})
    return findings
