"""Flags Kubernetes clusters with no etcd backup configured, risking total and unrecoverable loss of all cluster state on an etcd failure."""
from typing import Any


def audit(cluster: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not cluster.get("etcd_backup_enabled"):
        findings.append({"severity": "high", "issue": "Cluster has no etcd backup configured."})
    return findings
