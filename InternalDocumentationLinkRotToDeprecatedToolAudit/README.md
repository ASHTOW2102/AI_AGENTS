# InternalDocumentationLinkRotToDeprecatedToolAudit

Flags internal engineering documentation pages still linking to a tool or dashboard that has since been deprecated, sending readers to a dead end during onboarding or an incident.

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
