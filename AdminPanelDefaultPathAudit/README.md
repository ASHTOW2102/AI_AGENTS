# AdminPanelDefaultPathAudit

Flags admin or debug panels still reachable at a well-known default path with no additional access restriction.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
