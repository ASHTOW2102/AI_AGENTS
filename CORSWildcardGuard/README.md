# CORSWildcardGuard

Flags CORS policies that combine a wildcard Access-Control-Allow-Origin with Allow-Credentials, letting any site read authenticated responses.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
