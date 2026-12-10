# EdgeFunctionColdPathSecretAudit

Flags edge functions that fetch secrets from a slow cold-path on every invocation instead of caching within the runtime lifetime.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
