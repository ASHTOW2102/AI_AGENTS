# OAuthStateParameterAudit

Flags OAuth authorization code flows that do not validate the state parameter, leaving the flow open to CSRF that binds the victim's session to an attacker's authorization code.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
