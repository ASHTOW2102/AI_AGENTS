"""Flags load balancer routing rules where a rule's forwarding target resolves back to the same load balancer listener, creating an infinite request routing loop."""
from typing import Any


def audit(routing_rule: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if routing_rule.get("forward_target") == routing_rule.get("source_listener"):
        findings.append({"severity": "high", "issue": "Routing rule forwards back to its own source listener, creating an infinite loop."})
    return findings
