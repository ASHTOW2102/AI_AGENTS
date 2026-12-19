"""Audit data exports for retained directly-identifying fields."""
from typing import Any

DIRECT_IDENTIFIERS = {"full_name", "email", "phone_number", "home_address", "national_id"}


def audit(exports: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for export in exports:
        name = export.get("name", "<unknown>")
        fields = set(export.get("fields", []))
        is_external_export = export.get("is_external_export", False)

        exposed = fields & DIRECT_IDENTIFIERS
        if exposed and is_external_export:
            findings.append({
                "severity": "high",
                "issue": f"External export '{name}' retains direct identifier(s): {sorted(exposed)}.",
            })
        elif exposed:
            findings.append({
                "severity": "medium",
                "issue": f"Export '{name}' retains direct identifier(s): {sorted(exposed)}.",
            })
    return findings
