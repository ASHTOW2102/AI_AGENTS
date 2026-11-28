"""Flags services that deserialize untrusted input with a general-purpose deserializer instead of a safe, schema-constrained one, a common remote-code-execution vector."""
from typing import Any


def audit(service: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if service.get("deserializes_untrusted_input") and not service.get("uses_safe_deserializer"):
        findings.append({"severity": "high", "issue": "Untrusted input is deserialized with an unsafe, general-purpose deserializer."})
    return findings
