# DeserializationGuard

Flags services that deserialize untrusted input with a general-purpose deserializer instead of a safe, schema-constrained one, a common remote-code-execution vector.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
