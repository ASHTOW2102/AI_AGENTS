# GraphDatabaseTraversalDepthUnboundedAudit

Flags user-triggerable graph traversal queries with no maximum depth bound, especially over graphs that can contain cycles, risking a runaway or effectively infinite traversal.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
