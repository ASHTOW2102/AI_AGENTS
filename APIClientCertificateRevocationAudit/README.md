# APIClientCertificateRevocationAudit

Flags mutual TLS configurations that do not check client certificate revocation status, letting a compromised/revoked client certificate keep authenticating.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
