# APIIdempotencyKeyCollisionAcrossUsersAudit

Flags idempotency key implementations scoped globally instead of per-account, letting a replayed request from one user return another user's cached response.

## Usage

```python
from agent import audit

findings = audit([...])
```

Each finding is a dict with `severity` (`"high"`, `"medium"`, or `"low"`) and `issue` keys.

## Tests

```bash
python -m unittest discover -s tests
```
