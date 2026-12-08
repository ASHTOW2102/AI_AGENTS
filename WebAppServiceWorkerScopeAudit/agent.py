"""Flags service workers registered with a scope broader than the application path that needs it, letting the worker intercept fetch events for unrelated parts of the origin."""
from typing import Any


def audit(service_worker: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    scope = service_worker.get("scope", "/")
    required_scope = service_worker.get("required_scope", "/")
    if scope == "/" and required_scope != "/":
        findings.append({"severity": "low", "issue": f"Service worker is registered with scope '/' but only needs '{required_scope}'."})
    return findings
