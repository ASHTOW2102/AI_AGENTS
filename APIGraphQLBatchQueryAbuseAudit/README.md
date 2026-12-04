# APIGraphQLBatchQueryAbuseAudit

Flags GraphQL endpoints that allow unbounded batched queries/mutations in a single request, enabling rate-limit bypass and resource exhaustion.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
