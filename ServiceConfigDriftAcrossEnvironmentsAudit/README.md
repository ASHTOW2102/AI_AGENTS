# ServiceConfigDriftAcrossEnvironmentsAudit

Flags configuration drift between staging and production that isn't recorded as an intentional override, a common root cause of works-in-staging-breaks-in-prod incidents.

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
