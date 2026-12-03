# DatabaseIdleInTransactionAudit

Flags databases with no idle-in-transaction timeout, letting an abandoned open transaction hold locks and block other queries indefinitely.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
