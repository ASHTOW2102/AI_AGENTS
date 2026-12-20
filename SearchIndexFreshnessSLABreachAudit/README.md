# SearchIndexFreshnessSLABreachAudit

Flags search indexes whose last successful reindex is older than the freshness SLA the product promises users.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
