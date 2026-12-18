# RetryAfterHeaderIgnoredAudit

Flags HTTP clients that keep retrying immediately after a 429/503 response instead of honoring the server's Retry-After header.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
