"""Flags OAuth offline-access tokens for integrations that never get re-validated or expired."""

from typing import Any


def audit(integrations: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for integ in integrations:
        name = integ.get("integration_name", "unknown")
        has_offline_access = integ.get("has_offline_access_refresh_token", False)
        token_revoked_on_uninstall = integ.get("token_revoked_on_uninstall", False)
        periodic_reauth_required = integ.get("periodic_reauthorization_required", False)
        scope_includes_sensitive_data = integ.get("scope_includes_sensitive_data", False)

        if not has_offline_access or (token_revoked_on_uninstall and periodic_reauth_required):
            continue

        if scope_includes_sensitive_data and not token_revoked_on_uninstall:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} holds an offline-access refresh token scoped to sensitive data "
                    "that isn't revoked on uninstall, retaining indefinite access even after "
                    "the integration is removed."
                ),
            })
        elif not periodic_reauth_required:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} holds an offline-access refresh token with no periodic "
                    "reauthorization requirement."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} holds an offline-access refresh token that isn't revoked on "
                    "uninstall."
                ),
            })
    return findings
