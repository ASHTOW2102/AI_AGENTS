# CustomerAccountDeletionCascadeMissesAuditLogsAudit

Flags customer account deletion jobs whose cascading delete definition excludes the audit log table, so the account's personal data lingers in audit records even after a legally mandated deletion request is marked complete.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
