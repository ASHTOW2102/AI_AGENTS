# RaceConditionDoubleSpendAudit

Flags balance-deduction code paths that read-then-write a balance without a row lock or atomic decrement, enabling a double-spend race.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
