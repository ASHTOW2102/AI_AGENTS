# GitCommitEmailSpoofingAudit

Flags repositories that accept unsigned commits with an author email matching a trusted contributor, allowing identity spoofing in commit history and blame.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
