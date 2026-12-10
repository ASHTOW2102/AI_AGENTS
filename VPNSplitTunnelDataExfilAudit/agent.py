"""Flags VPN client configurations with split tunneling enabled for endpoints that handle sensitive corporate data."""
from typing import Any


def audit(vpn_config: dict) -> list[dict[str, str]]:
    findings = []
    if vpn_config.get("split_tunnel_enabled") and vpn_config.get("handles_sensitive_data"):
        findings.append({"severity": "high", "issue": "Split tunneling is enabled on an endpoint handling sensitive data, allowing traffic to bypass inspection."})
    if not vpn_config.get("dns_leak_protection"):
        findings.append({"severity": "medium", "issue": "No DNS leak protection configured for VPN client."})
    return findings
