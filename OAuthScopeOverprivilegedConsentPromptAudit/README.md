# OAuthScopeOverprivilegedConsentPromptAudit

Flags OAuth app registrations requesting broader scopes than the application's actual feature set uses, inflating the consent prompt and the impact of a leaked token.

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
