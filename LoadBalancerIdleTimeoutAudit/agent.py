"""Flags load balancers whose idle timeout is not shorter than the backend's own keep-alive timeout, risking the backend closing a connection the load balancer still considers live."""
from typing import Any


def audit(lb: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    idle_timeout = lb.get("idle_timeout_s", 0)
    backend_keep_alive = lb.get("backend_keep_alive_timeout_s", 0)
    if backend_keep_alive and idle_timeout >= backend_keep_alive:
        findings.append({"severity": "medium", "issue": f"LB idle timeout ({idle_timeout}s) is not shorter than the backend keep-alive timeout ({backend_keep_alive}s)."})
    return findings
