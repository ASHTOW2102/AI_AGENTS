# GitSubmoduleUntrustedURLAudit

Flags git submodules pointing at non-HTTPS or otherwise untrusted remote URLs, risking code injection during checkout/clone.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
