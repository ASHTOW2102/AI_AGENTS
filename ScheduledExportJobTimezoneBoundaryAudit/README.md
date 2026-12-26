# ScheduledExportJobTimezoneBoundaryAudit

Flags scheduled exports that compute their day or week boundary in a different timezone than the business actually operates in, which splits a single business day's records across two export files.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
