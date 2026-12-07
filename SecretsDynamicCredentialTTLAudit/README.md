# SecretsDynamicCredentialTTLAudit

Flags dynamically-issued database/cloud credentials with a TTL longer than the configured maximum recommended lifetime, increasing the exposure window if the credential leaks.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
