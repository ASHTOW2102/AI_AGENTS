# OnCallPagerFatigueAudit

Flags on-call rotations whose page volume is so high over a recent window that it risks alert fatigue and missed real incidents.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
