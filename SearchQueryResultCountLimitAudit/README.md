# SearchQueryResultCountLimitAudit

Flags search services with no enforced maximum result count, letting a broad query force the backend to materialize and return an unbounded result set.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
