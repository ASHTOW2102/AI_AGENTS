# FeatureRolloutPercentageStallAudit

Flags gradual feature rollouts that have stalled at a partial percentage for weeks or months, often meaning the ramp was forgotten rather than intentionally paused.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
