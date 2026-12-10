# CORSWildcardCredentialsAudit

Flags CORS configurations combining a wildcard origin with credentialed requests, which browsers forbid and often paper over with origin reflection.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
