"""Flags JWT verification code that accepts the 'none' algorithm or allows algorithm selection from the token header."""
from typing import Any


def audit(jwt_config: dict) -> list[dict[str, str]]:
    findings = []
    allowed = jwt_config.get("allowed_algorithms", [])
    if "none" in allowed:
        findings.append({"severity": "critical", "issue": "'none' algorithm is in the allowed algorithm list."})
    if jwt_config.get("algorithm_from_token_header"):
        findings.append({"severity": "critical", "issue": "Verification algorithm is selected from the untrusted token header."})
    return findings
