"""Flags pub/sub topics whose subscriber fanout ratio exceeds the configured threshold, risking a single publish overwhelming downstream consumer capacity."""
from typing import Any


def audit(topic: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    subscriber_count = topic.get("subscriber_count", 0)
    max_subscribers = topic.get("max_recommended_subscribers")
    if max_subscribers and subscriber_count > max_subscribers:
        findings.append({"severity": "medium", "issue": f"Topic has {subscriber_count} subscribers, exceeding the recommended fanout of {max_subscribers}."})
    return findings
