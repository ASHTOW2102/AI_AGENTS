# ServerlessColdStartConcurrencyAudit

Flags serverless functions experiencing more simultaneous cold starts than the configured concurrency ceiling.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
