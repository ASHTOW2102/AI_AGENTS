# StaticAssetCacheLeakWatch

Flags personalized, cacheable responses whose Vary header does not include the authorization dimension, letting a CDN serve one user's personalized response to another.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
