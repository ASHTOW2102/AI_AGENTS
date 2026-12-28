"""Flags write-then-read flows that read from a lagging replica right after writing to primary."""

from typing import Any


def audit(flows: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for flow in flows:
        name = flow.get("flow_name", "unknown")
        reads_from_replica_after_write = flow.get("reads_from_replica_immediately_after_write", False)
        typical_replication_lag_ms = flow.get("typical_replication_lag_ms", 0)
        uses_read_your_writes_routing = flow.get("uses_read_your_writes_routing", False)
        is_user_visible = flow.get("result_is_user_visible", False)

        if not reads_from_replica_after_write or uses_read_your_writes_routing:
            continue

        if typical_replication_lag_ms > 500 and is_user_visible:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} reads from a replica immediately after writing to primary, with "
                    f"{typical_replication_lag_ms}ms typical lag, and the result is directly "
                    "user-visible, risking the user not seeing their own write."
                ),
            })
        elif typical_replication_lag_ms > 500:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} reads from a replica immediately after writing to primary, with "
                    f"{typical_replication_lag_ms}ms typical lag."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} reads from a replica immediately after a primary write with no "
                    "read-your-writes routing, though lag is currently low."
                ),
            })
    return findings
