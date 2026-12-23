# FeatureFlagKillSwitchUntestedAudit

Flags feature-flag kill switches that have never actually been flipped off, meaning nobody knows if they would work during a real incident.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
