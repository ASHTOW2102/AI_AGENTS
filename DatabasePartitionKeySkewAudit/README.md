# DatabasePartitionKeySkewAudit

Flags table partitions whose row count has diverged from the average partition size by more than the configured skew ratio, indicating an uneven partition key distribution.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
