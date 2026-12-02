# ServiceMeshmTLSCertExpiryAudit

Flags service mesh mTLS certificates whose time until expiry has fallen below the configured minimum warning window.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
