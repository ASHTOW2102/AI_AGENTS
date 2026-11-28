"""Flags XML parsers with external entity expansion enabled, allowing XXE attacks that read local files or trigger SSRF through crafted XML input."""
from typing import Any


def audit(xml_parser: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if xml_parser.get("external_entity_expansion_enabled"):
        findings.append({"severity": "high", "issue": "XML parser has external entity expansion enabled, enabling XXE attacks."})
    return findings
