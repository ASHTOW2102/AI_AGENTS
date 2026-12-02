# APIBulkExportRateAudit

Flags bulk-export endpoints with no rate limiting, letting a single client scrape an entire dataset in one unthrottled pass.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
