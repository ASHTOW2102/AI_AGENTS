# PushNotificationTokenStaleAudit

Flags device push-notification tokens that have been invalid for a long time but are still targeted by every send, wasting throughput and skewing delivery metrics.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
