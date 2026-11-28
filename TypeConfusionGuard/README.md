# TypeConfusionGuard

Flags endpoints that do not strictly validate JSON field types, letting a string-expected field accept an array or object and confuse downstream logic.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
