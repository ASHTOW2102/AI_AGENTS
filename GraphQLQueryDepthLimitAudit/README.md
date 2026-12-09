# GraphQLQueryDepthLimitAudit

Flags GraphQL servers without query depth limits, which are vulnerable to deeply nested query denial-of-service.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
