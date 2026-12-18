# ConfigDriftAcrossEnvironmentsAudit

Flags configuration keys that differ unexpectedly between staging and production without a recorded justification.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
