# GraphQLBatchingAbuseWatch

Flags GraphQL servers with no limit on query aliases, letting a single request batch thousands of expensive operations and bypass per-request rate limiting.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
