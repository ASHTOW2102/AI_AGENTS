# BulkImportPartialRowFailureSwallowedAudit

Flags bulk import jobs that drop some rows but either mark the whole run successful or never tell the uploading user which rows failed and why.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
