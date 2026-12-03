"""Flags search services with no enforced maximum result count, letting a broad query force the backend to materialize and return an unbounded result set."""
from typing import Any


def audit(search: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not search.get("enforces_max_result_count"):
        findings.append({"severity": "medium", "issue": "Search service enforces no maximum result count."})
    return findings
