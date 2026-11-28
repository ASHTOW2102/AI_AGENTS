# WebhookReplayGuard

Flags signed webhooks whose signature does not include a timestamp, letting a captured request be replayed indefinitely with a still-valid signature.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
