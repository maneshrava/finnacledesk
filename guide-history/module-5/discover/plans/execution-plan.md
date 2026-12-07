# Execution Plan - Module 5

## Files to Change

### `links.py` (modify)
Fill in four functions that were defined but raised `NotImplementedError`:

1. **`sign(payload, key)`** - Implement HMAC-SHA256 signature generation using Python's `hmac` and `hashlib` modules, returning lowercase hex string.

2. **`make_token(claim_id, decision, expires_at, key)`** - Assemble the four-part token by joining the first three parts with dots, calling `sign()` for the fourth part.

3. **`check_token(token, key, now)`** - Parse the token, validate its form (claim ID pattern, decision values, numeric expiry, 64-char hex signature), verify the signature with `hmac.compare_digest`, check expiry, and return the appropriate tuple.

4. **`record_decision(conn, claim_id, new_status)`** - Execute one guarded UPDATE with a WHERE clause that includes `status = 'manager_review'`, check the row count, and return True (first click) or False (already decided).

No other files will be changed. The given files (`approvals.py`, `approval_pages.py`, `tests/test_module5.py`) remain unchanged.

## Tests to Write

No new tests are required. All verification uses the existing locked test file `tests/test_module5.py`, which contains:
- Signature verification tests
- Token creation and validation tests
- Timing attack prevention tests (signature comparison)
- First-click-wins database tests
- Boundary condition tests (expiry, malformed tokens)

## Tests to Run

1. **Unit tests:** `uv run pytest tests/test_module5.py` - Verifies all four functions work correctly in isolation
2. **Regression tests:** `uv run pytest` - Ensures earlier modules (1-4) still work
3. **Integration test:** `uv run approvals.py list` - Shows real claims with generated links
4. **End-to-end test:** `uv run approvals.py decide "<link>"` - Exercises the full flow including database transaction
5. **Code quality:** `uv run check.py` - Runs linting and style checks

## What We Will Not Do

- Change any file other than `links.py`
- Modify the locked test file `tests/test_module5.py`
- Add logging or debug output to the functions
- Create the secret key file (approvals.py handles this)
- Modify database schema or add new tables
- Change transaction handling (approvals.py manages this)
- Add input sanitization beyond form validation (the system is single-user on 127.0.0.1)
- Implement link revocation or expiry extension features
- Add a web UI for decision management (approval_pages.py provides this)

## Implementation Order

1. Implement `sign()` first - it's the foundation for `make_token()` and `check_token()`
2. Implement `make_token()` - straightforward assembly using `sign()`
3. Implement `check_token()` - most complex, requires parsing, validation, and signature comparison
4. Implement `record_decision()` - database operation, independent of the other three
5. Run all tests to verify integration
