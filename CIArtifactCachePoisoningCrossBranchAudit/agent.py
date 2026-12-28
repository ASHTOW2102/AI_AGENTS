"""Flags CI caches that can let an artifact from an untrusted branch be reused on a trusted branch."""

from typing import Any


def audit(cache_configs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for config in cache_configs:
        name = config.get("pipeline_name", "unknown")
        cache_key_includes_branch_trust_level = config.get("cache_key_includes_branch_trust_level", False)
        accepts_fork_pr_builds = config.get("accepts_fork_pr_builds", False)
        cache_shared_across_branches = config.get("cache_shared_across_branches", False)
        deploys_from_cached_artifact = config.get("deploys_from_cached_artifact", False)

        if cache_key_includes_branch_trust_level or not cache_shared_across_branches:
            continue

        if accepts_fork_pr_builds and deploys_from_cached_artifact:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} shares its build cache across branches with no trust-level "
                    "separation in the cache key, accepts fork PR builds, and deploys from the "
                    "cached artifact, enabling a cache-poisoning supply chain attack."
                ),
            })
        elif accepts_fork_pr_builds:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} shares its build cache across branches with no trust-level "
                    "separation and accepts fork PR builds."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} shares its build cache across branches with no trust-level "
                    "separation in the cache key."
                ),
            })
    return findings
