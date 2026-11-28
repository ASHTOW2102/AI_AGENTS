# CookieScopeSentry

Flags session cookies scoped to the parent domain, which sends them to every subdomain and widens the blast radius of an XSS bug on any one of them.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
