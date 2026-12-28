# ContainerLivenessProbeMisdiagnosisRestartLoopAudit

Flags liveness probes that check an external dependency instead of the process's own health, causing crash-restart loops when that dependency has a brief outage.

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
