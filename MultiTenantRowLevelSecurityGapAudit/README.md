# MultiTenantRowLevelSecurityGapAudit

Flags multi-tenant database tables whose queries rely solely on application-layer tenant filtering with no database-level row security as a backstop.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
