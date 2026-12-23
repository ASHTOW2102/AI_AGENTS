"""Audit API gateway route timeouts against the actual timeout of the upstream service they front."""
from typing import Any


def audit(routes: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for route in routes:
        path = route.get("path", "<unknown>")
        gateway_timeout_ms = route.get("gateway_timeout_ms", 0)
        upstream_timeout_ms = route.get("upstream_timeout_ms", 0)

        if gateway_timeout_ms > 0 and upstream_timeout_ms > gateway_timeout_ms:
            findings.append({
                "severity": "high",
                "issue": f"Route '{path}' has gateway timeout {gateway_timeout_ms}ms shorter than upstream timeout {upstream_timeout_ms}ms, causing premature client errors on slow-but-healthy requests.",
            })
        elif gateway_timeout_ms > 0 and gateway_timeout_ms - upstream_timeout_ms > 10000:
            findings.append({
                "severity": "medium",
                "issue": f"Route '{path}' has gateway timeout {gateway_timeout_ms}ms far exceeding upstream timeout {upstream_timeout_ms}ms, holding connections open needlessly after upstream already gave up.",
            })
    return findings
