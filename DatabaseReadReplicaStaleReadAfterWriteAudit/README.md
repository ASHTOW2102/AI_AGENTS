# DatabaseReadReplicaStaleReadAfterWriteAudit

Flags write-then-read flows that read from a lagging replica right after writing to primary, risking the user not seeing their own write.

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
