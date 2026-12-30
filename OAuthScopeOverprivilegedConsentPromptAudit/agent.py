"""Flags OAuth app registrations requesting broader scopes than the app's features actually use."""

from typing import Any


def audit(apps: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for app in apps:
        name = app.get("app_name", "unknown")
        requested_scopes = set(app.get("requested_scopes", []))
        used_scopes = set(app.get("scopes_actually_used", []))
        unused = requested_scopes - used_scopes
        includes_write_scope = app.get("unused_scope_includes_write_access", False)
        active_user_count = app.get("active_user_count", 0)

        if not unused:
            continue

        if includes_write_scope and active_user_count > 1000:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} requests {len(unused)} unused scope(s) ({', '.join(sorted(unused))}) "
                    f"including write access, granted by {active_user_count} users, inflating "
                    "the blast radius of a leaked token."
                ),
            })
        elif includes_write_scope:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} requests {len(unused)} unused scope(s) including write access "
                    f"({', '.join(sorted(unused))})."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} requests {len(unused)} unused scope(s): "
                    f"{', '.join(sorted(unused))}."
                ),
            })
    return findings
