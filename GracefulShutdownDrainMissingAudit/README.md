# GracefulShutdownDrainMissingAudit

Flags services that terminate on a shutdown signal without draining in-flight requests first, causing dropped connections during every deploy or autoscale-down event.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
