# DatabaseConnectionHandleLeakAudit

Flags application processes accumulating more leaked database connection handles than acceptable.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
