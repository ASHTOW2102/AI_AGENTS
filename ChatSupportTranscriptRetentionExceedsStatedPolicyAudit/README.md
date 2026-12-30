# ChatSupportTranscriptRetentionExceedsStatedPolicyAudit

Flags customer support chat transcripts still stored past the retention period stated in the company's own privacy policy, a gap between documented and actual practice.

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
