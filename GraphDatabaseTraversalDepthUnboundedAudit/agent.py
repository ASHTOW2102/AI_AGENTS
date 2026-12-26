"""Audit graph database query templates for traversals with no maximum depth bound."""
from typing import Any


def audit(queries: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for q in queries:
        name = q.get("name", "<unknown>")
        has_depth_limit = q.get("has_depth_limit", False)
        is_user_triggerable = q.get("is_user_triggerable", False)
        graph_can_have_cycles = q.get("graph_can_have_cycles", False)

        if not has_depth_limit and is_user_triggerable and graph_can_have_cycles:
            findings.append({
                "severity": "high",
                "issue": f"Query '{name}' is user-triggerable, has no depth limit, and traverses a graph that can contain cycles, risking an infinite or runaway traversal.",
            })
        elif not has_depth_limit and is_user_triggerable:
            findings.append({
                "severity": "medium",
                "issue": f"Query '{name}' is user-triggerable with no traversal depth limit.",
            })
    return findings
