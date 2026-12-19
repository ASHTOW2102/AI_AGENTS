# MobileAppCertificatePinningMissingAudit

Flags mobile app network clients that skip TLS certificate pinning for endpoints carrying authentication tokens or payment data.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
