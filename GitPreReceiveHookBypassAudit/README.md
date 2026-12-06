# GitPreReceiveHookBypassAudit

Flags git server configurations that allow administrators or specific roles to bypass pre-receive hooks, letting policy-violating commits (secrets, large files) skip enforcement.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
