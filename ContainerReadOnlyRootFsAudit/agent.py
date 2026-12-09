"""Flags containers running with a writable root filesystem when a read-only root is feasible."""
from typing import Any


def audit(container: dict) -> list[dict[str, str]]:
    findings = []
    if not container.get("read_only_root_fs") and not container.get("requires_root_write"):
        findings.append({"severity": "medium", "issue": "Container root filesystem is writable but no write requirement was declared."})
    if container.get("read_only_root_fs") and not container.get("tmp_volume_mounted") and container.get("needs_tmp_writes"):
        findings.append({"severity": "low", "issue": "Read-only root filesystem without a writable tmp volume for a workload that needs tmp writes."})
    return findings
