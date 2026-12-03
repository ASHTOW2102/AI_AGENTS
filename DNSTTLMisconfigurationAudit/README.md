# DNSTTLMisconfigurationAudit

Flags DNS records meant to support fast failover whose TTL is too high, so clients keep resolving to a dead target long after failover should have taken effect.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
