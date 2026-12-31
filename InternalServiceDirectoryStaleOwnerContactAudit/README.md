# InternalServiceDirectoryStaleOwnerContactAudit

Flags services in the internal service catalog whose listed owning team contact is stale, leaving nobody confirmed reachable to notify when the service breaks.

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
