# WebhookHmacVerificationGapAudit

Flags webhook receivers that do not verify sender signatures before processing payloads.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
