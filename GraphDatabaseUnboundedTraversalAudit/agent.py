"""Flags graph database queries that traverse relationships without a depth limit, risking runaway query cost."""
from typing import Any


def audit(query: dict) -> list[dict[str, str]]:
    findings = []
    if query.get("variable_length_path") and not query.get("max_depth"):
        findings.append({"severity": "high", "issue": "Variable-length path traversal has no maximum depth set."})
    max_depth = query.get("max_depth")
    if max_depth and max_depth > 10:
        findings.append({"severity": "low", "issue": f"Max traversal depth of {max_depth} is unusually high and may be costly."})
    return findings
