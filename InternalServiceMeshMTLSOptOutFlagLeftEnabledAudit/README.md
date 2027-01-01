# InternalServiceMeshMTLSOptOutFlagLeftEnabledAudit

Flags services still running with a temporary mTLS opt-out flag enabled in the service mesh, originally meant for a short migration window, especially when the service handles traffic from other teams that assume mesh-wide encryption is enforced.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
