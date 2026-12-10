# StaticSiteCSPReportOnlyAudit

Flags sites running a Content-Security-Policy in report-only mode indefinitely instead of enforcing it.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
