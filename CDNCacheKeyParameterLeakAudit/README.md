# CDNCacheKeyParameterLeakAudit

Flags CDN-cached endpoints that return personalized data without including the caller's identity in the cache key, which can serve one user's private response to another.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
