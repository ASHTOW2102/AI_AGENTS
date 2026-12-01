"""Flags service mesh JWT validation that does not check the audience claim, letting a token issued for one service be accepted by any other service in the mesh."""
from typing import Any


def audit(mesh: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not mesh.get("validates_jwt_audience"):
        findings.append({"severity": "high", "issue": "JWT validation does not check the audience claim."})
    return findings
