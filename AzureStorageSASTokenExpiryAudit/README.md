# AzureStorageSASTokenExpiryAudit

Flags Azure Storage SAS tokens issued with excessively long or no expiry, widening the exposure window if leaked.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
