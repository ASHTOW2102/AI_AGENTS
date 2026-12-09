# CDNCacheKeyQueryStringAudit

Flags CDN cache configurations that ignore query strings when caching responses that vary by query parameter.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
