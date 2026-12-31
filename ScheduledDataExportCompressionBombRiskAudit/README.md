# ScheduledDataExportCompressionBombRiskAudit

Flags scheduled export jobs that decompress external archive files with no size or compression ratio limit, exposing them to a compression-bomb resource exhaustion attack.

## Usage

```python
from agent import audit

findings = audit([...])
```

Each finding is a dict with `severity` (`"high"`, `"medium"`, or `"low"`) and `issue` keys.

## Tests

```bash
python -m unittest discover -s tests
```
