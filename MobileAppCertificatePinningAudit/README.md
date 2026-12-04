# MobileAppCertificatePinningAudit

Flags mobile app network clients with no TLS certificate pinning, leaving them vulnerable to interception via a trusted-but-malicious or mis-issued certificate.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
