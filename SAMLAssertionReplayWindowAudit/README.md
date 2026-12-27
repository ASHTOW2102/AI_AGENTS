# SAMLAssertionReplayWindowAudit

Flags SAML SSO integrations exposed to assertion replay because assertion IDs aren't tracked or the replay window is too wide.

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
