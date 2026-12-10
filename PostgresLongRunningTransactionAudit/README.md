# PostgresLongRunningTransactionAudit

Flags PostgreSQL transactions open for longer than safe thresholds, which block vacuum and hold locks.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
