# ServerlessColdStartLatencyAudit

Flags serverless functions whose measured cold start latency exceeds the configured acceptable threshold for latency-sensitive paths.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
