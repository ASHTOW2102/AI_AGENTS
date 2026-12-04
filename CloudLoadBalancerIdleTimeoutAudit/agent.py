"""Flags load balancer idle timeout settings that are shorter than the backend application's keep-alive timeout, causing premature connection resets."""
from typing import Any


def audit(load_balancer: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    lb_idle_timeout = load_balancer.get("idle_timeout_seconds", 0)
    backend_keepalive = load_balancer.get("backend_keepalive_timeout_seconds")
    if backend_keepalive and lb_idle_timeout < backend_keepalive:
        findings.append({"severity": "medium", "issue": "Load balancer idle timeout is shorter than backend keep-alive, causing premature resets."})
    return findings
