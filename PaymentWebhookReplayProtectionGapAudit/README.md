# PaymentWebhookReplayProtectionGapAudit

Flags payment webhook handlers that trigger actual fund movement but never deduplicate by event ID, so a replayed or retried webhook delivery can double-process a payment.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
