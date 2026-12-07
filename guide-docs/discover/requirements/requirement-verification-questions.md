# Requirement Verification Questions - Module 5

## Q1: Token validation strictness
When validating a token's form, should `check_token()` accept any claim ID starting with letters and containing a dash and numbers, or only the exact pattern `EXP-` followed by digits?

A. Accept `EXP-` followed by digits only (strict pattern matching)  
B. Accept any claim ID format (flexible pattern matching)  
C. Accept letters, dash, then numbers in any arrangement  
D. Other (please describe)

**Recommended:** A - The tests and docstring show `EXP-0035` as the pattern; strict validation prevents accidents.

[Answer]:A

---

## Q2: Error handling for malformed tokens
If a token has the right number of parts (4) but one part is invalid (e.g., expiry contains letters), should the function:

A. Return `("invalid", "", "")` immediately  
B. Try to parse as much as possible, then return invalid  
C. Raise an exception  
D. Other (please describe)

**Recommended:** A - Fail fast and return the standard invalid tuple; the caller doesn't need details about why it's invalid.

[Answer]:A

---

## Q3: Expiry boundary condition
The docstring says "now is at or after the expiry" means expired. Should a token created with `expires_at = 1000` be:

A. Valid when `now = 999`, expired when `now = 1000`  
B. Valid when `now = 999`, valid when `now = 1000`, expired when `now = 1001`  
C. Other (please describe)

**Recommended:** A - "at or after" in the docstring means `now >= expires_at` triggers expiry.

[Answer]:A

---

## Q4: Decision validation in check_token
Should `check_token()` validate that the decision field is exactly "approve" or "reject", or accept any string?

A. Only accept "approve" or "reject" (strict validation)  
B. Accept any non-empty string (flexible)  
C. Accept any string including empty  
D. Other (please describe)

**Recommended:** A - The docstring specifies "approve or reject"; strict validation catches errors early.

[Answer]:A

---

## Q5: Database error handling in record_decision
If the UPDATE in `record_decision()` fails (e.g., database locked, constraint violation), should the function:

A. Let the exception propagate to the caller  
B. Catch and return False  
C. Catch, log, then return False  
D. Other (please describe)

**Recommended:** A - The caller (approvals.py) manages the transaction and can handle exceptions appropriately; don't hide errors.

[Answer]:A

---

## Assumptions

1. **Character encoding:** All string inputs (claim_id, decision, token) are UTF-8, and the signature payload is encoded as UTF-8 bytes before hashing.

2. **Signature format:** The 64-character hex signature uses lowercase letters a-f, not uppercase A-F.

3. **Token parts separator:** The token uses exactly three dots to separate its four parts, with no leading or trailing dots.

4. **Empty database connection:** `record_decision()` receives an open, valid connection and doesn't need to validate it or handle None.

5. **Transaction isolation:** The caller ensures appropriate transaction isolation (approvals.py uses IMMEDIATE); `record_decision()` focuses only on the UPDATE logic.

6. **Whitespace in tokens:** Tokens should not have leading/trailing whitespace when passed to check_token (but we'll handle it gracefully with strip if present).

Please review these assumptions and let me know if any need adjustment.
