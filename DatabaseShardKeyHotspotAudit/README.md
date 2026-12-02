# DatabaseShardKeyHotspotAudit

Flags sharded tables whose shard key has fewer distinct values than there are shards, guaranteeing some shards receive zero traffic while others become hotspots.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
