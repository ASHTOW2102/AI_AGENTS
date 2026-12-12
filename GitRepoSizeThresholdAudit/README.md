# GitRepoSizeThresholdAudit

Flags git repositories whose total size exceeds the recommended threshold for clone performance.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
