"""Flags Elasticsearch indices with shard counts poorly suited to cluster node count, risking uneven allocation."""
from typing import Any


def audit(index: dict) -> list[dict[str, str]]:
    findings = []
    shards = index.get("primary_shards", 1)
    nodes = index.get("cluster_node_count", 1)
    if nodes and shards > nodes * 3:
        findings.append({"severity": "medium", "issue": f"{shards} primary shards across {nodes} nodes leads to excessive shard-to-node ratio."})
    if shards == 1 and index.get("expected_growth") == "high":
        findings.append({"severity": "low", "issue": "Single primary shard configured for an index with high expected growth."})
    return findings
