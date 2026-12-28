# CustomerSegmentExportStaleFilterCriteriaAudit

Flags recurring marketing segment exports whose filter criteria predate a since-changed business rule, silently targeting the wrong audience.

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
