# MultiRegionDeploymentDriftAudit

Flags deployment regions whose running version has drifted from the rest of the fleet, especially when the gap has persisted for weeks, risking inconsistent behavior by geography.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
