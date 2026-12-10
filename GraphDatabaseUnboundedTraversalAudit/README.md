# GraphDatabaseUnboundedTraversalAudit

Flags graph database queries that traverse relationships without a depth limit, risking runaway query cost.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
