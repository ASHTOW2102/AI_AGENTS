# APIEndpointVersionDeprecationNoticeAudit

Flags deprecated API endpoint versions that are past their sunset date but still return 200 responses with no deprecation header, giving callers no signal to migrate.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
