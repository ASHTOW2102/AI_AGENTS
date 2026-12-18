# SoftDeleteLeakageAudit

Flags read queries against soft-deletable tables that forgot to filter out rows already marked deleted, surfacing stale data.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
