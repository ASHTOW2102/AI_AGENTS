# FileUploadExtensionSpoofAudit

Flags file-upload handlers that trust the client-supplied file extension or MIME type instead of inspecting actual file content.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
