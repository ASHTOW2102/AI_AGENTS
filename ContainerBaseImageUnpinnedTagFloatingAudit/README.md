# ContainerBaseImageUnpinnedTagFloatingAudit

Flags container build definitions that reference a base image by a floating tag like 'latest' instead of a digest, letting an unreviewed upstream update silently change what ships.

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
