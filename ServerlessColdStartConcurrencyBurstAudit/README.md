# ServerlessColdStartConcurrencyBurstAudit

Flags serverless functions whose burst concurrency limit is lower than the peak concurrent invocation count observed, causing throttled invocations during traffic spikes.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
