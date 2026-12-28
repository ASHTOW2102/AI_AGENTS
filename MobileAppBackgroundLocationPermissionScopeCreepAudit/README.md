# MobileAppBackgroundLocationPermissionScopeCreepAudit

Flags mobile app features that request background location permission for a capability that only ever needs foreground access, inflating the app's privacy footprint.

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
