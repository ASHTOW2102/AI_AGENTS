# APIRequestBodySizeLimitMissingAudit

Flags upload endpoints with no request body size limit, especially unauthenticated ones, letting anyone exhaust disk or memory with an oversized request.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
