# Code Generation Plan - Module 5

## Step 1: Implement `sign()` function
- [x] Import `hmac` and `hashlib` modules at the top of `links.py`
- [x] Encode the payload string to UTF-8 bytes
- [x] Create HMAC-SHA256 using `hmac.new(key, payload_bytes, hashlib.sha256)`
- [x] Get the digest and convert to lowercase hexadecimal string using `.hexdigest()`
- [x] Return the 64-character hex string
- [x] Verify: runs `test_the_signature_is_hmac_sha256_in_hex`

## Step 2: Implement `make_token()` function
- [x] Construct the payload by joining `claim_id`, `decision`, and `str(expires_at)` with dots
- [x] Call `sign(payload, key)` to get the signature
- [x] Join the payload and signature with a dot to form the complete token
- [x] Return the four-part token string
- [x] Verify: runs `test_a_good_link_works`

## Step 3: Implement `check_token()` function - Part A: Parsing and form validation
- [x] Split the token string on dots; if not exactly 4 parts, return `("invalid", "", "")`
- [x] Extract the four parts: `claim_id`, `decision`, `expiry_str`, `provided_signature`
- [x] Validate claim_id matches pattern `EXP-` followed by digits using regex or string methods
- [x] Validate decision is exactly "approve" or "reject"
- [x] Validate expiry_str contains only digits
- [x] Validate provided_signature is exactly 64 characters and all are hex digits (0-9, a-f)
- [x] If any validation fails, return `("invalid", "", "")`

## Step 4: Implement `check_token()` function - Part B: Signature verification
- [x] Reconstruct the payload from the first three parts: `f"{claim_id}.{decision}.{expiry_str}"`
- [x] Call `sign(payload, key)` to compute the expected signature
- [x] Compare using `hmac.compare_digest(provided_signature, expected_signature)`
- [x] If signatures don't match, return `("invalid", "", "")`

## Step 5: Implement `check_token()` function - Part C: Expiry check
- [x] Convert `expiry_str` to integer: `expires_at = int(expiry_str)`
- [x] Check if `now >= expires_at` (at or after expiry means expired)
- [x] If expired, return `("expired", claim_id, decision)`
- [x] If all checks pass, return `("ok", claim_id, decision)`
- [x] Verify: runs all token validation tests (changed letter, wrong key, bad form, expired)

## Step 6: Implement `record_decision()` function
- [x] Execute UPDATE with parameterized query: `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`
- [x] Pass parameters: `(new_status, claim_id)`
- [x] Get the row count from cursor: `cursor.rowcount`
- [x] Return `True` if rowcount is 1 (first click), `False` if 0 (already decided)
- [x] Do not call `commit()` or `rollback()` - let the caller manage the transaction
- [x] Verify: runs all record_decision tests (first click, second click, wrong status)

## Step 7: Run all Module 5 tests
- [x] Execute `uv run pytest tests/test_module5.py -v`
- [x] Verify all tests pass
- [x] If any fail, review the failure, fix the issue, and re-run

## Step 8: Run regression tests
- [x] Execute `uv run pytest`
- [x] Verify all tests from earlier modules still pass
- [x] If any fail, investigate whether the change to links.py affected them (it shouldn't)

## Step 9: Run integration tests
- [x] Execute `uv run approvals.py list` to see waiting claims with links
- [x] If no claims are waiting, file RC-10: `uv run ask.py --receipt receipts/RC-10.png --as E013`, then `uv run ask.py "Yes, file it" --as E013`
- [x] Copy one Approve link from the output

## Step 10: Run end-to-end test
- [x] Execute `uv run approvals.py decide "<approve_link>"` and verify output is "Decision recorded: approved"
- [x] Execute the same command again and verify output is "Decision already recorded"

## Step 11: Run code quality checks
- [x] Execute `uv run check.py`
- [x] Verify all checks pass
- [x] If any fail, fix formatting or style issues

## Step 12: Prepare test report
- [x] Collect all test outputs (pytest summary, approvals.py outputs, check.py output)
- [x] Write a short test report documenting that all success criteria are met
- [x] Include quoted output from each test command
