# WebAppReportingAPIEndpointAudit

Flags web apps with a CSP/Reporting-API report-to endpoint that is publicly writable with no authentication, allowing a flood of forged violation reports.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
