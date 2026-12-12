# GraphQLBatchingAbuseAudit

Flags GraphQL requests batching more queries per call than the configured abuse threshold.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
