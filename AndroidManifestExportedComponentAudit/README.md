# AndroidManifestExportedComponentAudit

Flags Android app components marked exported without an intent filter, unintentionally exposing them to other apps.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
