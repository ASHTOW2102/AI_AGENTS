"""Audit scheduled cache warming jobs for races against deployments."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("runs_independently_of_deploy_pipeline", False)
        flag_b = item.get("warms_cache_keyed_by_build_version", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Cache warm job '{name}' runs independently of deploys and warms a build-versioned cache.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Cache warm job '{name}' runs independently of deploys.",
            })
    return findings
