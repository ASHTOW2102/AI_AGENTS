# MobileAppForceUpdateExcludesOfflineUsersAudit

Flags mobile app force-update logic that requires a live network call to check the minimum supported version, and blocks app launch entirely until that check succeeds, stranding offline users who cannot launch the app at all.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
