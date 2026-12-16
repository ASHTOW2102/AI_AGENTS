# WebhookRetryBackoffMissingAudit

Flags outbound webhook delivery configs that retry on failure without any exponential backoff, risking a retry storm against a struggling receiver.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
