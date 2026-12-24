# CheckoutInventoryOversellRaceAudit

Flags low-stock SKUs whose checkout flow reserves inventory non-atomically, so concurrent checkouts can both succeed and sell more units than actually exist.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
