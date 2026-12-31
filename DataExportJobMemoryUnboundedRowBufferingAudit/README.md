# DataExportJobMemoryUnboundedRowBufferingAudit

Flags data export jobs that buffer the entire query result set in memory instead of streaming rows, causing an out-of-memory crash once the source table grows large enough.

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
