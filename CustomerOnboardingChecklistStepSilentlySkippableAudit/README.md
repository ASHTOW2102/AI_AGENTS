# CustomerOnboardingChecklistStepSilentlySkippableAudit

Flags customer onboarding checklist steps that the UI allows a user to skip without recording that the skip happened, especially when the step gates a compliance requirement, leaving no trail showing the requirement was ever bypassed.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
