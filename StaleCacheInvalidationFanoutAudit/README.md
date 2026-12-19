# StaleCacheInvalidationFanoutAudit

Flags cache invalidation logic that only clears a single key when the underlying change actually affects several derived cache keys, leaving the rest stale.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
