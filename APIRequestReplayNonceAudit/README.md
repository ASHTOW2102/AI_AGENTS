# APIRequestReplayNonceAudit

Flags API endpoints requiring request signing but accepting any nonce value without tracking previously-seen nonces, allowing a captured signed request to be replayed.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
