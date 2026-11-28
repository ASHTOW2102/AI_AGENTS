"""Flags admin routes reachable from the public internet with no separate network-level restriction, relying on application auth alone as the only barrier."""
from typing import Any


def audit(admin_route: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if admin_route.get("reachable_from_public_internet") and not admin_route.get("network_restriction_enforced"):
        findings.append({"severity": "high", "issue": "Admin route is reachable from the public internet with no network-level restriction."})
    return findings
