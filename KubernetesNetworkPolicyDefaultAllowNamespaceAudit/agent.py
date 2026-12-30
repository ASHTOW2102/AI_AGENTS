"""Flags Kubernetes namespaces with no default-deny NetworkPolicy in place."""

from typing import Any


def audit(namespaces: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for ns in namespaces:
        name = ns.get("namespace_name", "unknown")
        has_default_deny_policy = ns.get("has_default_deny_network_policy", False)
        hosts_sensitive_workload = ns.get("hosts_sensitive_workload", False)
        pod_count = ns.get("pod_count", 0)
        is_multi_tenant_cluster = ns.get("is_multi_tenant_cluster", False)

        if has_default_deny_policy:
            continue

        if hosts_sensitive_workload and is_multi_tenant_cluster:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} has no default-deny NetworkPolicy, hosts a sensitive workload, "
                    f"and runs in a multi-tenant cluster with {pod_count} pods free to reach it."
                ),
            })
        elif hosts_sensitive_workload:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} has no default-deny NetworkPolicy and hosts a sensitive workload."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} has no default-deny NetworkPolicy, leaving its {pod_count} pods "
                    "reachable from any other pod in the cluster by default."
                ),
            })
    return findings
