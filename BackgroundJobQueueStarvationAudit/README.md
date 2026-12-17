# BackgroundJobQueueStarvationAudit

Flags low-priority background job queues that have gone unprocessed for an extended stretch because higher-priority queues keep winning worker capacity.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
