"""Audit service call graphs for circular dependency chains that risk deadlock or cascading retries."""
from typing import Any


def audit(edges: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    adjacency: dict[str, set[str]] = {}
    for edge in edges:
        caller = edge.get("caller", "<unknown>")
        callee = edge.get("callee", "<unknown>")
        adjacency.setdefault(caller, set()).add(callee)

    for caller, callees in adjacency.items():
        for callee in callees:
            if caller in adjacency.get(callee, set()):
                pair = tuple(sorted((caller, callee)))
                issue = f"Services '{pair[0]}' and '{pair[1]}' call each other directly, forming a circular dependency."
                if not any(f["issue"] == issue for f in findings):
                    findings.append({"severity": "high", "issue": issue})
    return findings
