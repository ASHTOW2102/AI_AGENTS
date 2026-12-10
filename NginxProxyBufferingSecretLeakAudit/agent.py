"""Flags nginx reverse proxy configurations that buffer and log upstream responses containing sensitive headers."""
from typing import Any


def audit(nginx_config: dict) -> list[dict[str, str]]:
    findings = []
    if nginx_config.get("logs_upstream_headers") and nginx_config.get("upstream_has_auth_headers"):
        findings.append({"severity": "high", "issue": "Upstream authorization headers are being logged by the proxy."})
    if nginx_config.get("proxy_buffering") and nginx_config.get("buffer_to_disk") and not nginx_config.get("secure_temp_path"):
        findings.append({"severity": "medium", "issue": "Response buffering to disk without a secured temp path for proxied responses."})
    return findings
