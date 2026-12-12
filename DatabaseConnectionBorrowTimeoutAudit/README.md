# DatabaseConnectionBorrowTimeoutAudit

Flags connection pool checkouts that wait longer than the acceptable threshold to borrow a connection.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
