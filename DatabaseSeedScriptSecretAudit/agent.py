"""Audit database seed scripts for embedded real-looking secrets."""
from typing import Any
import re

SECRET_LIKE_PATTERN = re.compile(r"(sk_live_|AKIA[0-9A-Z]{16}|ghp_[0-9a-zA-Z]{30,})")


def audit(seed_scripts: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for script in seed_scripts:
        path = script.get("path", "<unknown>")
        content = script.get("content", "")
        runs_in_production = script.get("runs_in_production", False)

        if SECRET_LIKE_PATTERN.search(content):
            severity = "high" if runs_in_production else "medium"
            findings.append({
                "severity": severity,
                "issue": f"Seed script '{path}' embeds what looks like a real credential.",
            })
    return findings
