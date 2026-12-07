"""Flags ClusterRoleBindings that grant a role with wildcard verbs/resources to a broad subject like a default service account, giving cluster-wide admin-equivalent access."""
from typing import Any


def audit(binding: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if binding.get("role_has_wildcard_permissions") and binding.get("subject_is_broad"):
        findings.append({"severity": "high", "issue": "ClusterRoleBinding grants wildcard permissions to a broad subject, giving cluster-wide admin-equivalent access."})
    return findings
