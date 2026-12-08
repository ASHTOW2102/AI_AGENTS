# CloudCustomerManagedKeyFallbackAudit

Flags encryption configurations that silently fall back to a provider-managed key when the customer-managed key is unavailable, instead of failing the request.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
