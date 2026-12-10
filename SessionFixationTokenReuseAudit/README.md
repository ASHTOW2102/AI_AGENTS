# SessionFixationTokenReuseAudit

Flags authentication flows that do not rotate the session token after login, enabling session fixation attacks.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
