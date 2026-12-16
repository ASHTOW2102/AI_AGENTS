# GraphQLNestedQueryDepthGuardAudit

Flags GraphQL endpoints that accept deeply nested queries without a depth or complexity limit, a common denial-of-service vector.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
