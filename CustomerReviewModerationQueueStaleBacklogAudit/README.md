# CustomerReviewModerationQueueStaleBacklogAudit

Flags customer review moderation queues whose backlog has aged past the moderation SLA, especially when unreviewed submissions auto-publish after a timeout, letting unmoderated content go live purely because the queue fell behind.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
