# Northwind procurement — rules for Copilot

## What this project is
A Python tool that checks Northwind purchase requests against approval rules, and `docs/SOP.md` is the source of truth for those rules.

## How we write code
- Use type hints on every function, and a one-line docstring.
- All money is in INR as whole numbers. Use the `LAKH` constant, never a hard-coded `100000`.
- Keep approval thresholds in named constants, and if code and `docs/SOP.md` disagree, follow the SOP.

## Tests
- Every new or changed function gets a pytest test in `tests/`.
- Never edit or delete a test to make it pass.
- Run `python -m pytest -q` before you say you are done.