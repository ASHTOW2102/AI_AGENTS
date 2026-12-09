# CertificatePinningStalenessAudit

Flags mobile/client apps with certificate pins that are near expiry without a documented rotation plan.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
