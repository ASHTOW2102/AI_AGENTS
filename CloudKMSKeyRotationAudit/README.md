# CloudKMSKeyRotationAudit

Flags customer-managed KMS keys with automatic rotation disabled, leaving the same key material in use indefinitely.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
