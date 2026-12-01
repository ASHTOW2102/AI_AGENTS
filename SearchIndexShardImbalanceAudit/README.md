# SearchIndexShardImbalanceAudit

Flags search indexes whose largest shard is more than double the size of its smallest, concentrating query load and risking uneven node pressure.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
