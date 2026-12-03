# GitLargeFileHistoryAudit

Flags repositories whose history contains a blob larger than the configured acceptable size with no Git LFS in use, permanently bloating every future clone.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
