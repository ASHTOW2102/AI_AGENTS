# ContainerAppArmorProfileAudit

Flags containers running with the AppArmor profile set to unconfined, removing mandatory access control restrictions on syscalls and file access.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
