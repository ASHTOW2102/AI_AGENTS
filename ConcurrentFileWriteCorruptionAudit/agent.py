"""Audit file-write code for missing atomic write-and-rename semantics."""
from typing import Any


def audit(write_paths: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for write_path in write_paths:
        name = write_path.get("name", "<unknown>")
        uses_atomic_rename = write_path.get("uses_atomic_rename", False)
        multiple_writers_possible = write_path.get("multiple_writers_possible", False)

        if not uses_atomic_rename and multiple_writers_possible:
            findings.append({
                "severity": "high",
                "issue": f"Write path '{name}' allows concurrent writers without atomic write-and-rename.",
            })
        elif not uses_atomic_rename:
            findings.append({
                "severity": "low",
                "issue": f"Write path '{name}' does not use atomic write-and-rename.",
            })
    return findings
