# APIIdempotentRetryCollapseAudit

Flags expensive endpoints that do not collapse concurrent identical requests into one execution, letting a client's naive retry storm multiply redundant work.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
