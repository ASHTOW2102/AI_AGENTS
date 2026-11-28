"""Flags web servers that serve dotfiles with a .env file present in the webroot, exposing every secret it contains to a direct URL request."""
from typing import Any


def audit(web_server: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if web_server.get("serves_dotfiles") and web_server.get("env_file_present_in_webroot"):
        findings.append({"severity": "high", "issue": "Server serves dotfiles and a .env file is present in the webroot."})
    return findings
