# WebAppLocalStorageTokenAudit

Flags web apps storing auth tokens in localStorage/sessionStorage, where they are readable by any script on the page and thus exposed to XSS-based theft.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
