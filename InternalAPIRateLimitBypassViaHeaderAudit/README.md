# InternalAPIRateLimitBypassViaHeaderAudit

Flags API gateways that exempt requests from rate limiting based on a client-supplied header with no server-side verification, letting any caller claim the bypass simply by sending that header.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
