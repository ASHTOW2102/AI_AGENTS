# DataExportEncryptionAtRestGapAudit

Flags scheduled data exports written to intermediate storage without encryption at rest, especially ones containing sensitive data that then sit around for the full retention window.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
