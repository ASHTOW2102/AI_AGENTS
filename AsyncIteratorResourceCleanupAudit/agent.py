"""Audit async iterators for resource cleanup on early consumer exit."""
from typing import Any


def audit(iterators: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for iterator in iterators:
        name = iterator.get("name", "<unknown>")
        holds_open_resource = iterator.get("holds_open_resource", False)
        uses_try_finally_cleanup = iterator.get("uses_try_finally_cleanup", False)

        if holds_open_resource and not uses_try_finally_cleanup:
            findings.append({
                "severity": "high",
                "issue": f"Iterator '{name}' holds an open resource with no try/finally cleanup for early exit.",
            })
    return findings
