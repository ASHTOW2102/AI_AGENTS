"""Flags service mesh shadow/mirror traffic configurations that forward requests containing live production data to a non-production shadow destination."""
from typing import Any


def audit(mirror_config: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if mirror_config.get("mirrors_production_traffic") and mirror_config.get("destination_is_non_production") and not mirror_config.get("payload_sanitized"):
        findings.append({"severity": "high", "issue": "Production traffic is mirrored to a non-production destination without sanitizing the payload."})
    return findings
