# CertificateAuthorityTrustChainLengthAudit

Flags TLS certificate chains longer than the recommended maximum, risking validation issues on constrained clients.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
