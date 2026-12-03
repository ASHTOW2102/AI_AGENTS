# WebAppAutocompletePasswordFieldAudit

Flags password fields with autocomplete left fully open ('on'), letting the browser cache and offer up the credential on a shared or public computer.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
