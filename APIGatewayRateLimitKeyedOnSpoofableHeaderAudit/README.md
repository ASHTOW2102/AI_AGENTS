# APIGatewayRateLimitKeyedOnSpoofableHeaderAudit

Flags API gateway rate limit rules that key on a client-supplied header such as a client ID, without the gateway verifying that header against an authenticated identity, letting a caller bypass the limit by rotating the header value.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
