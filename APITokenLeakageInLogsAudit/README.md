# APITokenLeakageInLogsAudit

Flags API request/response logging configurations that record raw auth tokens or API keys in plaintext log output.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
