# MultiFactorAuthRecoveryCodeSingleUseViolationAudit

Flags MFA recovery code implementations that accept a code more than once, turning a single-use backup credential into a reusable bypass if captured.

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
