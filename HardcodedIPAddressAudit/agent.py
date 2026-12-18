"""Audit source files for hardcoded IP addresses."""
from typing import Any
import re

IP_PATTERN = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
LOCAL_PREFIXES = ("127.", "0.0.0.0", "10.", "192.168.")


def audit(files: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for file in files:
        path = file.get("path", "<unknown>")
        content = file.get("content", "")
        is_production_code = file.get("is_production_code", True)

        matches = [ip for ip in IP_PATTERN.findall(content) if not ip.startswith(LOCAL_PREFIXES)]
        if matches and is_production_code:
            findings.append({
                "severity": "high",
                "issue": f"'{path}' hardcodes external IP address(es): {', '.join(sorted(set(matches)))}.",
            })
        elif matches:
            findings.append({
                "severity": "medium",
                "issue": f"'{path}' hardcodes external IP address(es): {', '.join(sorted(set(matches)))}.",
            })
    return findings
