"""Flags CSV exports writing user-supplied fields without escaping spreadsheet formula triggers."""

from typing import Any


def audit(exports: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for export in exports:
        name = export.get("export_name", "unknown")
        escapes_formula_characters = export.get("escapes_leading_formula_characters", False)
        includes_user_supplied_fields = export.get("includes_user_supplied_text_fields", False)
        exported_by_finance_or_admin_staff = export.get("exported_by_finance_or_admin_staff", False)

        if escapes_formula_characters or not includes_user_supplied_fields:
            continue

        if exported_by_finance_or_admin_staff:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} writes user-supplied text fields into CSV cells without escaping "
                    "leading formula characters, and is routinely opened by finance or admin "
                    "staff in spreadsheet software, risking formula injection execution."
                ),
            })
        else:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} writes user-supplied text fields into CSV cells without escaping "
                    "leading formula characters."
                ),
            })
    return findings
