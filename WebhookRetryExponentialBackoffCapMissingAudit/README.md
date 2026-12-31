# WebhookRetryExponentialBackoffCapMissingAudit

Flags webhook delivery retry policies using exponential backoff with no maximum delay cap, letting a long outage push retry intervals out to absurd lengths.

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
