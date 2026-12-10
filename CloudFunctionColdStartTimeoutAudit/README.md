# CloudFunctionColdStartTimeoutAudit

Flags serverless functions with timeout settings too close to observed cold-start latency, risking spurious failures.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
