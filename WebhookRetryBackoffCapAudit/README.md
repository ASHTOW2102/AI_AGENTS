# WebhookRetryBackoffCapAudit

Flags webhook retry backoff configurations whose maximum delay exceeds the configured cap.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
