# DuplicateNotificationSuppressionAudit

Flags notification channels that lack deduplication, letting the same event re-trigger repeated alerts to the same user.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
