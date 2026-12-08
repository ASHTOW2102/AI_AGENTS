# APIGraphQLAliasOverloadAudit

Flags GraphQL endpoints that allow an unbounded number of field aliases in a single query, letting a caller request the same expensive field hundreds of times to exhaust resources.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
