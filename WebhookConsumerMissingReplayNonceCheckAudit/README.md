# WebhookConsumerMissingReplayNonceCheckAudit

Flags webhook consumer endpoints that verify a payload's signature but never check whether its nonce or event ID has already been processed, especially when the payload triggers a financial action that should only ever happen once.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
