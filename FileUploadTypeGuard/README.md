# FileUploadTypeGuard

Flags file upload endpoints with no content-type allowlist, letting a client upload an executable or script disguised with any extension.

## Usage

```python
from agent import audit

findings = audit({...})
```

Each finding is a dict with `severity` and `issue` keys.
