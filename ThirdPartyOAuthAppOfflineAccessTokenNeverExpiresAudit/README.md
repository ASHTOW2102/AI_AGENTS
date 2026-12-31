# ThirdPartyOAuthAppOfflineAccessTokenNeverExpiresAudit

Flags third-party integrations granted an OAuth offline-access refresh token that never gets re-validated or revoked, retaining indefinite access even after uninstall.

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
