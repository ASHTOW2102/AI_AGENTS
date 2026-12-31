# CustomerSupportScreenShareSessionRecordingConsentGapAudit

Flags support team screen-share sessions recorded for training or QA without explicit customer consent, risking a privacy complaint and an unusable, improperly retained recording.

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
