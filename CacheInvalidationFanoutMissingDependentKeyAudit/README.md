# CacheInvalidationFanoutMissingDependentKeyAudit

Flags entities with derived cache keys that are not invalidated when the source entity is written, so frequently-updated data keeps serving stale derived values.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
