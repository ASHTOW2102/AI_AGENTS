# APIKeyRotationBreaksLongRunningJobAudit

Flags long-running jobs that cache their API credentials once at startup but can run longer than the key rotation interval, risking mid-run authentication failures once the cached key is revoked.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
