# APIVersionSunsetHeaderIgnoredAudit

Flags API clients still calling a deprecated API version close to or past its published sunset date, before the hard cutoff breaks them.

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
