# APIKeyScopeCreepAudit

Flags API keys that have accumulated more granted scopes than their original baseline.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
