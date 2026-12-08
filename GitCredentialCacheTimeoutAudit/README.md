# GitCredentialCacheTimeoutAudit

Flags git credential cache configurations with a timeout so long that cached plaintext credentials remain in memory far beyond a typical work session.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
