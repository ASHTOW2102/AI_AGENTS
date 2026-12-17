# APIRateLimitHeaderMissingAudit

Flags rate-limited API responses that omit standard rate-limit headers, leaving clients unable to back off intelligently.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
