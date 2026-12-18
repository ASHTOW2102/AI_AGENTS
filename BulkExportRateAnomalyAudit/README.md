# BulkExportRateAnomalyAudit

Flags accounts whose data-export volume suddenly spikes far beyond their historical baseline, a common sign of data exfiltration.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
