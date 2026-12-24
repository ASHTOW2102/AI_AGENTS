# ChaosExperimentBlastRadiusUnboundedAudit

Flags production-targeting chaos experiments with no blast-radius limit or automatic abort condition, risking an experiment turning into a real outage.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
