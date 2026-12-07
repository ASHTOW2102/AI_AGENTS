# WebAppUpgradeInsecureRequestsAudit

Flags HTTPS pages that load mixed-origin subresources over plain HTTP instead of relying on the upgrade-insecure-requests CSP directive or rewritten URLs.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
