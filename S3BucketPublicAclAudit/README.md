# S3BucketPublicAclAudit

Flags S3 buckets with public-read or public-write ACLs that may expose sensitive data.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
