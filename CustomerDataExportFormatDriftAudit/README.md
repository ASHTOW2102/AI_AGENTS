# CustomerDataExportFormatDriftAudit

Flags customer-facing data export jobs that have drifted from their documented schema, either dropping a promised field or silently adding an undocumented one that downstream consumers do not expect.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
