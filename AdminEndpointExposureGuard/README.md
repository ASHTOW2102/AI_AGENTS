# AdminEndpointExposureGuard

Flags admin routes reachable from the public internet with no separate network-level restriction, relying on application auth alone as the only barrier.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
