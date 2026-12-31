# CustomerAddressValidationBypassAllowsUndeliverableOrderAudit

Flags checkout flows that let customers bypass address validation warnings and still submit an order, leading to a predictable rate of undeliverable shipments.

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
