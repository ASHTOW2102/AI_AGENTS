"""Audit automated dependency-update pull requests for auto-merge rules that skip CI or review gating."""
from typing import Any


def audit(rules: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for rule in rules:
        repo = rule.get("repo", "<unknown>")
        auto_merges_major_bumps = rule.get("auto_merges_major_bumps", False)
        requires_ci_pass = rule.get("requires_ci_pass", True)

        if auto_merges_major_bumps and not requires_ci_pass:
            findings.append({
                "severity": "high",
                "issue": f"Repo '{repo}' auto-merges major dependency version bumps without requiring CI to pass.",
            })
        elif auto_merges_major_bumps:
            findings.append({
                "severity": "medium",
                "issue": f"Repo '{repo}' auto-merges major dependency version bumps, which can include breaking changes.",
            })
    return findings
