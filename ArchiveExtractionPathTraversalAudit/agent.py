"""Audit archive extraction for path-traversal exposure."""
from typing import Any


def audit(extractors: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for extractor in extractors:
        name = extractor.get("name", "<unknown>")
        validates_entry_paths = extractor.get("validates_entry_paths", False)
        extracts_untrusted_archives = extractor.get("extracts_untrusted_archives", False)

        if extracts_untrusted_archives and not validates_entry_paths:
            findings.append({
                "severity": "high",
                "issue": f"Extractor '{name}' extracts untrusted archives without validating entry paths.",
            })
        elif not validates_entry_paths:
            findings.append({
                "severity": "medium",
                "issue": f"Extractor '{name}' does not validate archive entry paths.",
            })
    return findings
