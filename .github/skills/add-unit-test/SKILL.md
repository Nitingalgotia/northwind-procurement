---
name: add-unit-test
description: Writes pytest unit tests for a function in this project, so use it when asked to add or update tests for a new or changed function.
argument-hint: [file and function name]
---

# Add unit tests

1. Read the function and the SOP rule it implements (docs/SOP.md).
2. Write tests in the matching file under `tests/`.
3. Cover the normal case, the boundary value (such as exactly one `LAKH`), and one bad input.
4. Do not change the function itself. If a test fails, report it as a possible bug.
5. Run `python -m pytest -q` and show the result.