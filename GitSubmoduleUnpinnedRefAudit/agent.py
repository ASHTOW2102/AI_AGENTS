"""Audit git submodule references for ones tracking a branch instead of a pinned commit."""
from typing import Any


def audit(submodules: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for sub in submodules:
        path = sub.get("path", "<unknown>")
        tracks_branch = sub.get("tracks_branch", False)
        is_third_party = sub.get("is_third_party", False)

        if tracks_branch and is_third_party:
            findings.append({
                "severity": "high",
                "issue": f"Third-party submodule '{path}' tracks a branch instead of a pinned commit, so a build can silently pull in upstream changes.",
            })
        elif tracks_branch:
            findings.append({
                "severity": "medium",
                "issue": f"Submodule '{path}' tracks a branch instead of a pinned commit.",
            })
    return findings
