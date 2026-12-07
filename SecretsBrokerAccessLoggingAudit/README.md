# SecretsBrokerAccessLoggingAudit

Flags secrets broker/vault deployments with access audit logging disabled, making it impossible to determine which identity read a given secret after a leak.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
