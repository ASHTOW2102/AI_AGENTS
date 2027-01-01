# InternalAdminImpersonationSessionNoAuditLogAudit

Flags internal admin tool impersonation sessions that were started without writing an audit log entry, especially when the session grants write access to the impersonated customer's account.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
