# AdminImpersonationAuditLogGapAudit

Flags impersonation sessions where actions were taken but the audit log never recorded which admin was actually behind the wheel, breaking accountability for support-tool abuse.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
