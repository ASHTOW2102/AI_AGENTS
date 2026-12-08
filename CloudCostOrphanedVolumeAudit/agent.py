"""Flags block storage volumes that remain provisioned and billed after their attached instance was terminated, with no deletion-on-termination policy applied."""
from typing import Any


def audit(volume: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if volume.get("attached_instance_terminated") and not volume.get("was_deleted_on_termination"):
        findings.append({"severity": "low", "issue": "Volume remains provisioned and billed after its attached instance was terminated."})
    return findings
