# StorageLifecycleTransitionCostAudit

Flags storage buckets with no lifecycle rule even though their objects are old enough that transitioning to cold storage or expiring them would meaningfully cut cost.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
