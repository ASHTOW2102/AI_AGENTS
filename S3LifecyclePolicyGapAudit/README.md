# S3LifecyclePolicyGapAudit

Flags S3 buckets that have gone without a lifecycle policy review longer than the allowed period.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
