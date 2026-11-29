# RobotLocalizationConfidenceAudit

Flags robots operating with a localization confidence below the minimum required threshold while taking no corrective action for it.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
