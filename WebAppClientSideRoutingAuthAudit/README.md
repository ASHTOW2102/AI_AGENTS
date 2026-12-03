# WebAppClientSideRoutingAuthAudit

Flags single-page apps that enforce route authorization only in client-side routing logic without also enforcing it on the underlying API calls.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
