# ExportedDataAnonymizationGapAudit

Flags analytics or research data exports that retain directly identifying fields instead of the anonymized/pseudonymized versions the export policy requires.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
