# DataWarehouseColumnPIITaggingGapAudit

Flags warehouse columns that look like PII but carry no sensitivity tag, so column-level masking and access policies silently never apply to them.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
