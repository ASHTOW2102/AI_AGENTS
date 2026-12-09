# ElasticsearchShardAllocationAudit

Flags Elasticsearch indices with shard counts poorly suited to cluster node count, risking uneven allocation.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
