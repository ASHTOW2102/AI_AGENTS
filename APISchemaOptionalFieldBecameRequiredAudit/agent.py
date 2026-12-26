"""Audit API schema version history for fields that went from optional to required, which breaks any client still omitting them."""
from typing import Any


def audit(changes: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for change in changes:
        field = change.get("field", "<unknown>")
        became_required = change.get("became_required", False)
        pct_clients_omitting_field = change.get("pct_clients_omitting_field", 0)

        if became_required and pct_clients_omitting_field >= 5:
            findings.append({
                "severity": "high",
                "issue": f"Field '{field}' became required while {pct_clients_omitting_field}% of clients still omit it, breaking them on the next call.",
            })
        elif became_required and pct_clients_omitting_field > 0:
            findings.append({
                "severity": "medium",
                "issue": f"Field '{field}' became required while a small share of clients still omit it.",
            })
    return findings
