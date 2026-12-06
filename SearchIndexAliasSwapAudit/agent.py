"""Flags search index alias swaps performed without first validating the new index's document count against the old one, risking silent promotion of an incomplete reindex."""
from typing import Any


def audit(alias_swap: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not alias_swap.get("document_count_validated_before_swap"):
        findings.append({"severity": "medium", "issue": "Alias swap was performed without validating the new index's document count first."})
    return findings
