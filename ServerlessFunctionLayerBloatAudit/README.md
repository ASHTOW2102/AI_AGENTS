# ServerlessFunctionLayerBloatAudit

Flags serverless function deployment packages whose layer size has exceeded the configured size threshold, slowing cold starts and risking the platform's package size limit.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
