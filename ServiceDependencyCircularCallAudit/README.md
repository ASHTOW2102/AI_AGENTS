# ServiceDependencyCircularCallAudit

Flags pairs of services that call each other directly, a circular dependency that risks deadlock under load and makes safe independent deploys impossible.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
