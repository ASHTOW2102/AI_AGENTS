# TokenLeakScout

Flags endpoints that accept an auth token in the URL query string, where it ends up captured in server, proxy, and browser history logs.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
