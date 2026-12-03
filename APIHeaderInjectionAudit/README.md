# APIHeaderInjectionAudit

Flags endpoints that reflect user input into response headers without sanitizing it, enabling header/CRLF injection and response splitting.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
