# CustomerEmailUnsubscribeLinkBrokenForSegmentAudit

Flags marketing email templates whose unsubscribe link fails to resolve for a specific customer segment, leaving those recipients with no working way to opt out.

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
