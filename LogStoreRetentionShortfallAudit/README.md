# LogStoreRetentionShortfallAudit

Flags log storage configurations whose retention period falls short of compliance requirements.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
