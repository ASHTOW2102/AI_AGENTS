"""Flags file handlers that build a filesystem path from user input without normalizing and validating it, enabling path traversal outside the intended directory."""
from typing import Any


def audit(file_handler: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if file_handler.get("builds_path_from_user_input") and not file_handler.get("normalizes_and_validates_path"):
        findings.append({"severity": "high", "issue": "File path is built from user input with no normalization/validation, enabling path traversal."})
    return findings
