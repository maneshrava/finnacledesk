# Requirements - Module 5: Signed Links and "First Click Wins"

## Goal

Implement four functions in `links.py` that enable the manager to approve or reject claims through signed, tamper-proof links. Two security guarantees: cryptographic signatures prevent link forgery or alteration, and database guards ensure only the first decision is recorded, even under concurrent access.

## Functional Requirements

### FR1: HMAC-SHA256 signature generation
`sign(payload, key)` creates an HMAC-SHA256 signature of the UTF-8-encoded payload using the provided key, returning exactly 64 lowercase hexadecimal characters.

**Test:** `uv run pytest tests/test_module5.py::test_the_signature_is_hmac_sha256_in_hex` verifies the signature matches the expected hex string for known inputs, differs for different payloads or keys, and contains only hex characters.

### FR2: Token creation
`make_token(claim_id, decision, expires_at, key)` assembles a token in the format `claim_id.decision.expires_at.signature`, where the signature covers the first three parts joined by dots.

**Test:** `uv run pytest tests/test_module5.py::test_a_good_link_works` verifies the token has four dot-separated parts and passes validation.

### FR3: Token validation with signature verification
`check_token(token, key, now)` returns `("ok", claim_id, decision)` only when the token has the correct form (claim ID pattern `EXP-` followed by digits, decision is "approve" or "reject", expiry is numeric, signature is 64 hex chars), the signature matches (compared with `hmac.compare_digest` for constant-time comparison), and the current time is before expiry (`now < expires_at`).

**Test:** `uv run pytest tests/test_module5.py::test_a_changed_letter_is_refused` verifies any character change returns `("invalid", "", "")`. `test_a_link_signed_with_another_key_is_refused` and `test_a_badly_formed_token_is_refused` verify signature and form validation. `test_an_expired_link_is_refused` verifies expiry returns `("expired", claim_id, decision)` when `now >= expires_at`.

### FR4: First-click-wins decision recording
`record_decision(conn, claim_id, new_status)` executes one UPDATE statement: `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`. It returns True if exactly one row changed (this was the first click), or False if zero rows changed (someone already decided). It does not commit.

**Test:** `uv run pytest tests/test_module5.py::test_the_first_click_records_the_decision` verifies the first call returns True and updates the database. `test_a_second_click_changes_nothing` verifies the second call returns False and leaves the database unchanged. `test_a_claim_that_is_not_waiting_is_never_changed` verifies claims with other statuses are not affected.

## Guardrails

### G1: Timing attack prevention
Signature comparison uses `hmac.compare_digest()`, never `==`. Direct comparison would reveal how many characters matched through timing differences, enabling attackers to forge signatures character by character.

**Enforcement:** Code review during implementation. The test suite doesn't measure timing, but `test_a_changed_letter_is_refused` and `test_a_link_signed_with_another_key_is_refused` verify that invalid signatures are rejected.

### G2: Race condition prevention
`record_decision()` uses one guarded UPDATE whose WHERE clause includes `status = 'manager_review'`. It never reads the status separately and then writes. If two clicks arrive simultaneously, only one UPDATE will find `status = 'manager_review'` and change exactly one row; the other will find the status already changed and affect zero rows.

**Enforcement:** Direct implementation in code. `test_a_second_click_changes_nothing` verifies the behavior, though it runs sequentially rather than concurrently.

### G3: No transaction control in record_decision
`record_decision()` performs the UPDATE only; it does not call `commit()` or `rollback()`. The caller (`approvals.py`) manages the transaction and decides whether to commit based on the return value.

**Enforcement:** Code review during implementation. No test directly verifies the absence of commit, but the function's integration with `approvals.decide()` will fail if commits are added.

### G4: Key confidentiality
The secret key is never printed, logged, or committed to version control. `data/approval.key` is already in `.gitignore`.

**Enforcement:** `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` before commit verifies no keys are staged. `git check-ignore data/approval.key` verifies the key file is ignored.

## Success Criteria Summary

1. All tests in `tests/test_module5.py` pass
2. All existing tests (Modules 1-4) still pass
3. `uv run approvals.py list` shows waiting claims with valid links
4. `uv run approvals.py decide "<link>"` records the decision once only
5. `uv run check.py` passes all checks
