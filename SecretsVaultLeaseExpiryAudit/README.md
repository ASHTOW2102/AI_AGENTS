# SecretsVaultLeaseExpiryAudit

Flags dynamic secrets vault leases that have exceeded their TTL without being renewed, leaving stale credentials that should have been revoked.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
