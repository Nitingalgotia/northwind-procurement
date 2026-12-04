# Northwind procurement

Northwind's purchase-order rules (docs/SOP.md), written as Python.

```
procurement/
  suppliers.py   who we can buy from
  approvals.py   who approves an order (SOP rule 1)
  rules.py       three quotes and KYC (SOP rules 2 and 3)
  po.py          process one request from start to finish
tests/           pytest tests
docs/SOP.md      the SOP itself
check_lab.py     checks your lab work: python check_lab.py 5.1
```

Run the tests: `python -m pytest -q`
