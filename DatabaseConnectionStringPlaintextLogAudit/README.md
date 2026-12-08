# DatabaseConnectionStringPlaintextLogAudit

Flags application startup/error logging that prints the full database connection string including credentials in plaintext when a connection attempt fails.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
