# GraphQLQueryComplexityUnboundedAudit

Flags GraphQL endpoints with no query complexity or depth limit, which lets a single crafted query exhaust server resources.

## Usage

```python
from agent import audit

findings = audit([...])
```

Each finding is a dict with `severity` (`"high"`, `"medium"`, or `"low"`) and `issue` keys.

## Tests

```bash
python -m unittest discover -s tests
```
