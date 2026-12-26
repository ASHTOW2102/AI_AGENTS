# MobilePushCertificateExpiryAudit

Flags mobile push notification certificates approaching expiry while still serving active devices, since an expired push cert silently stops all notifications for that platform.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
