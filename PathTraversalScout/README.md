# PathTraversalScout

Flags file handlers that build a filesystem path from user input without normalizing and validating it, enabling path traversal outside the intended directory.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
