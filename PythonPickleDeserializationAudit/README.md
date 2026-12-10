# PythonPickleDeserializationAudit

Flags code paths that deserialize pickle data from untrusted or network-sourced input.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
