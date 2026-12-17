# LogPIIRedactionGapAudit

Flags log fields known to carry personally identifiable information that are not passing through a redaction filter before being written.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
