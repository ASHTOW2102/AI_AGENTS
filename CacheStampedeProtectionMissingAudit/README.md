# CacheStampedeProtectionMissingAudit

Flags cache entries with high read concurrency and no lock or early-refresh protection, risking a stampede on expiry.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
