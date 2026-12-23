# DatabaseReplicationFailoverUntestedAudit

Flags production database clusters whose automatic failover has gone untested for a long stretch, or that have no automatic failover configured at all.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
