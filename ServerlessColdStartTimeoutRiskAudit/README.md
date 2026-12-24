# ServerlessColdStartTimeoutRiskAudit

Flags serverless functions whose cold-start latency eats up a large share of the caller's timeout budget with no provisioned concurrency to avoid it.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
