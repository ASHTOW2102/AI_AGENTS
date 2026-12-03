# ServerlessProvisionedConcurrencyAudit

Flags latency-sensitive serverless functions with no provisioned concurrency, leaving every scale-up event exposed to cold-start latency.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
