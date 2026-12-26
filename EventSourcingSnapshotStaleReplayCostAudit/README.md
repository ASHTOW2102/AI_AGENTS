# EventSourcingSnapshotStaleReplayCostAudit

Flags event-sourced aggregates whose snapshot has fallen far behind the target interval, so reconstructing current state means replaying thousands of events on every read.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
