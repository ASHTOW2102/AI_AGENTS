"""Flags safety-critical ROS topics configured with best-effort QoS instead of reliable delivery, letting critical messages silently drop."""
from typing import Any


def audit(topic: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if topic.get("is_safety_critical") and topic.get("qos_reliability") != "reliable":
        findings.append({"severity": "high", "issue": f"Safety-critical topic uses '{topic.get('qos_reliability')}' QoS instead of reliable delivery."})
    return findings
