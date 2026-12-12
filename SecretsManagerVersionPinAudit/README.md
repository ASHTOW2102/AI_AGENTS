# SecretsManagerVersionPinAudit

Flags application configs pinned to a secrets manager version too far behind the latest rotation.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
