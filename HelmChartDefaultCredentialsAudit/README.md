# HelmChartDefaultCredentialsAudit

Flags Helm charts shipping default, hardcoded credentials in values.yaml instead of requiring explicit secrets.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
