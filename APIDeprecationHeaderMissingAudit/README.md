# APIDeprecationHeaderMissingAudit

Flags deprecated API endpoints missing the deprecation header on more routes than allowed.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
