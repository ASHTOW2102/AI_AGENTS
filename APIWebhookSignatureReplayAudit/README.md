# APIWebhookSignatureReplayAudit

Flags webhook receivers that validate the payload signature but not a timestamp/nonce, allowing a captured valid request to be replayed indefinitely.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
