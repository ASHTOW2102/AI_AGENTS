"""Flags code paths that deserialize pickle data from untrusted or network-sourced input."""
from typing import Any


def audit(code_path: dict) -> list[dict[str, str]]:
    findings = []
    if code_path.get("uses_pickle_loads") and code_path.get("input_source") in ("network", "user_upload"):
        findings.append({"severity": "critical", "issue": f"pickle.loads is used on {code_path.get('input_source')}-sourced data, enabling arbitrary code execution."})
    return findings
