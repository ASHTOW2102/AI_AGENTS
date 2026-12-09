"""Flags OAuth client registrations using wildcard or overly broad redirect URI patterns."""
from typing import Any


def audit(client: dict) -> list[dict[str, str]]:
    findings = []
    uris = client.get("redirect_uris", [])
    wildcard_uris = [u for u in uris if "*" in u]
    if wildcard_uris:
        findings.append({"severity": "high", "issue": f"{len(wildcard_uris)} redirect URI(s) contain wildcards, enabling open redirect abuse."})
    http_uris = [u for u in uris if u.startswith("http://") and "localhost" not in u]
    if http_uris:
        findings.append({"severity": "medium", "issue": "Non-localhost redirect URIs use plain HTTP instead of HTTPS."})
    return findings
