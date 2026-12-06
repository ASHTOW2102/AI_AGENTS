# WebAppCookiePrefixAudit

Flags security-sensitive cookies that omit the __Secure- or __Host- name prefix, losing the browser-enforced guarantees those prefixes provide against scope and downgrade attacks.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
