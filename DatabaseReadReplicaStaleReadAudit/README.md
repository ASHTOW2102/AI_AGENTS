# DatabaseReadReplicaStaleReadAudit

Flags read traffic routed to a replica whose replication lag exceeds the consistency window the calling feature actually requires.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
