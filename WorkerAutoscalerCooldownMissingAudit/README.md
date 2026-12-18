# WorkerAutoscalerCooldownMissingAudit

Flags autoscaling groups with no scale-down cooldown period, which thrash workers up and down under bursty load.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
