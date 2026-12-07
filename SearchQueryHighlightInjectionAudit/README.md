# SearchQueryHighlightInjectionAudit

Flags search result highlighting that inserts raw HTML highlight tags around unescaped user-controlled match terms, enabling stored or reflected XSS via crafted search terms.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
