# MessageQueueDeadLetterAlertingGapAudit

Flags dead-letter queues that are actively receiving messages but have no alert configured, letting poison messages pile up unnoticed.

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
