"""Flags pods that automount the default service account token despite never calling the Kubernetes API, giving a compromised container unnecessary cluster credentials."""
from typing import Any


def audit(pod: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if pod.get("automount_service_account_token") and not pod.get("calls_kubernetes_api"):
        findings.append({"severity": "medium", "issue": "Pod automounts the service account token but never calls the Kubernetes API."})
    return findings
