# BulkEmailUnsubscribeLinkMissingAudit

Flags bulk/marketing email templates that omit a one-click unsubscribe link, risking spam complaints and compliance violations.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
