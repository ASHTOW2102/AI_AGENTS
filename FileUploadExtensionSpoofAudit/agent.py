"""Audit file-upload handlers for extension/MIME-type trust issues."""
from typing import Any


def audit(upload_handlers: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for handler in upload_handlers:
        name = handler.get("name", "<unknown>")
        validates_content_type_by_magic_bytes = handler.get("validates_content_type_by_magic_bytes", False)
        allows_executable_extensions = handler.get("allows_executable_extensions", False)

        if not validates_content_type_by_magic_bytes and allows_executable_extensions:
            findings.append({
                "severity": "high",
                "issue": f"Upload handler '{name}' trusts client-supplied type and allows executable extensions.",
            })
        elif not validates_content_type_by_magic_bytes:
            findings.append({
                "severity": "medium",
                "issue": f"Upload handler '{name}' does not verify file content against its declared type.",
            })
    return findings
