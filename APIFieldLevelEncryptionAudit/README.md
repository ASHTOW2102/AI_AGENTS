# APIFieldLevelEncryptionAudit

Flags PII fields with no field-level encryption, leaving them readable in plaintext to anyone with database access even if transport and disk encryption are in place.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
