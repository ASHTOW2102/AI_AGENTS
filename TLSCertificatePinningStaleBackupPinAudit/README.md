# TLSCertificatePinningStaleBackupPinAudit

Flags certificate-pinning configurations whose backup pin is stale relative to the primary certificate's rotation, risking a hard outage for installed apps.

## Usage

```python
from agent import audit

findings = audit([...])
```

Each finding is a dict with `severity` (`"high"`, `"medium"`, or `"low"`) and `issue` keys.

## Tests

```bash
python -m unittest discover -s tests
```
