# DatabaseLockEscalationAudit

Flags long-running queries whose row-lock count has crossed the configured threshold where the database engine escalates to a table-level lock, blocking unrelated writers.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
