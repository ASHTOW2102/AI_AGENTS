# IAMAccessKeyAgeAudit

Flags IAM access keys older than the organization's maximum rotation age.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
