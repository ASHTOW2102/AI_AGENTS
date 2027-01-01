# APIRequestIdempotencyKeyTTLTooShortAudit

Flags API idempotency keys whose server-side TTL expires before the client's own retry window closes, letting a retried request that arrives after expiry be treated as new and double-process a non-idempotent mutation.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
