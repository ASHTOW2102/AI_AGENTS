"""Flags search result highlighting that inserts raw HTML highlight tags around unescaped user-controlled match terms, enabling stored or reflected XSS via crafted search terms."""
from typing import Any


def audit(highlighter: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if highlighter.get("renders_raw_html") and not highlighter.get("escapes_matched_terms"):
        findings.append({"severity": "high", "issue": "Search highlighter renders raw HTML without escaping matched terms, enabling XSS."})
    return findings
