# AdminPanelExportCSVFormulaInjectionAudit

Flags admin panel CSV exports that write user-supplied text fields without escaping leading formula characters, enabling formula injection when opened in spreadsheet software.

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
