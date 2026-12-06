# Execution Plan: Module 4 — Claim Decision in Code

## Files to Change

**1. `claim_rules.py`**
Replace the `raise NotImplementedError` in `decide_claim()` with the implementation of the three rules (FIN-001, FIN-003, FIN-008) and the decision logic. This is the only application file that changes.

## Tests to Run

**1. Module 4 unit tests:** `uv run pytest tests/test_module4.py`
All 11 tests in the locked test file must pass. These test each rule individually, the decision logic, and the check structure.

**2. Full test suite:** `uv run pytest`
All tests from earlier modules must still pass to ensure we haven't broken anything.

**3. Integration test via chat page:** 
- `uv run ask.py --receipt receipts/RC-14.png --as E012` (upload and read the receipt)
- `uv run ask.py "Yes, file it" --as E012` (confirm and file the claim)
- Expected result: "Approved automatically (AUTO-001)"

This tests the full flow: receipt reading, decision logic, and the desk's guardrails.

**4. Code quality checks:** `uv run check.py`
All style, linting, and security checks must pass.

**5. Key check on staged files:** `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"`
Must find nothing (no API keys embedded in code).

## What We Will Not Do

**1. Change the locked test file:** `tests/test_module4.py` is given and must not be modified. If we want additional tests, we'll add them in a separate file.

**2. Change the wrapper functions:** `claim_decision.py`, `receipt_reader.py`, `receipt_flow.py`, `claims_store.py`, and `handler.py` are given and work as-is. We only fill in `decide_claim()`.

**3. Add validation to `decide_claim()`:** Since the function receives validated data from the wrapper, we won't add redundant input validation. The function assumes well-formed inputs.

**4. Add extra features:** This module delivers `decide_claim()` only. Any suggestions for improvements (such as logging, additional test cases, or refactoring opportunities) will be noted at the end but not implemented now.

## Summary

One file changes (`claim_rules.py`), five test checks run (unit tests, full suite, integration, code quality, key check), and the given files stay unchanged. The implementation is small (about 50-60 lines) but safety-critical: it's where code prevents an AI from being tricked into approving fraudulent claims.
