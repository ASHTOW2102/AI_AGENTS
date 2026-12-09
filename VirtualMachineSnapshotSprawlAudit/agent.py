"""Flags virtual machines accumulating old snapshots that consume storage and degrade performance."""
from typing import Any


def audit(vm: dict) -> list[dict[str, str]]:
    findings = []
    snapshots = vm.get("snapshot_count", 0)
    if snapshots > 5:
        findings.append({"severity": "medium", "issue": f"VM has {snapshots} snapshots, risking storage bloat and performance degradation."})
    oldest_age = vm.get("oldest_snapshot_age_days", 0)
    if oldest_age and oldest_age > 90:
        findings.append({"severity": "low", "issue": f"Oldest snapshot is {oldest_age} days old and may no longer be needed."})
    return findings
