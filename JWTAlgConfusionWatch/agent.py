"""Flags JWT verifiers that accept the 'none' algorithm or trust the algorithm named in the token header instead of a server-side allowlist, both classic signature-bypass bugs."""
from typing import Any


def audit(jwt_verifier: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if jwt_verifier.get("accepts_none_algorithm"):
        findings.append({"severity": "high", "issue": "Verifier accepts the 'none' algorithm, allowing unsigned tokens."})
    if jwt_verifier.get("trusts_algorithm_from_token_header"):
        findings.append({"severity": "high", "issue": "Verifier trusts the algorithm named in the token header instead of a fixed allowlist."})
    return findings
