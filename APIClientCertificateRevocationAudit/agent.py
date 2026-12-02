"""Flags mutual TLS configurations that do not check client certificate revocation status, letting a compromised/revoked client certificate keep authenticating."""
from typing import Any


def audit(mtls_config: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not mtls_config.get("checks_revocation_status"):
        findings.append({"severity": "high", "issue": "mTLS config does not check client certificate revocation status."})
    return findings
