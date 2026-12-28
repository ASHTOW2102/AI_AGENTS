# EmployeeOffboardingThirdPartySaaSAccessLingersAudit

Flags offboarded employees who may still have active access to a third-party SaaS tool that isn't connected to the central identity provider.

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
