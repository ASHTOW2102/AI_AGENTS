# SearchQuerySyntaxInjectionAudit

Flags search endpoints that interpolate raw user input into a query-language string (e.g. Lucene/Elasticsearch DSL) without escaping reserved syntax characters.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
