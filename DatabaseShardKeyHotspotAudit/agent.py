"""Flags sharded tables whose shard key has fewer distinct values than there are shards, guaranteeing some shards receive zero traffic while others become hotspots."""
from typing import Any


def audit(table: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    cardinality = table.get("shard_key_cardinality", 0)
    shard_count = table.get("shard_count", 0)
    if shard_count and cardinality < shard_count:
        findings.append({"severity": "high", "issue": f"Shard key cardinality ({cardinality}) is lower than the shard count ({shard_count}), guaranteeing hotspots."})
    return findings
