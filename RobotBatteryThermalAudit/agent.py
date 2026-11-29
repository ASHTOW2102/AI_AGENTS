"""Flags robot battery packs running above their rated safe temperature, a precursor to thermal runaway."""
from typing import Any


def audit(battery: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    temperature = battery.get("temperature_c", 0)
    max_safe = battery.get("max_safe_temperature_c", 0)
    if max_safe and temperature > max_safe:
        findings.append({"severity": "high", "issue": f"Battery temperature ({temperature}C) exceeds the rated safe maximum ({max_safe}C)."})
    return findings
