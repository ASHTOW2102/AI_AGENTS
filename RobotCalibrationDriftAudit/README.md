# RobotCalibrationDriftAudit

Flags robot sensors that have gone uncalibrated past their own configured maximum calibration interval.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
