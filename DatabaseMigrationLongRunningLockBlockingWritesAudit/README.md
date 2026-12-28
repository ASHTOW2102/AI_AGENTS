# DatabaseMigrationLongRunningLockBlockingWritesAudit

Flags schema migrations whose exclusive table lock duration exceeds the application's write timeout budget, causing a wave of write failures during deploy.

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
