# SearchQueryTimeoutAudit

Flags search services with no per-query timeout, letting a single expensive query tie up resources indefinitely.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
